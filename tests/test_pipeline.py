"""Automated data, ETL transformation, SQL DDL, and PBIP/PBIR integrity tests.

Uses Python standard library unittest so it runs with zero extra installs locally
and seamlessly in GitHub Actions CI.
"""

import json
import pathlib
import re
import sys
import unittest
import xml.etree.ElementTree as ET

import pandas as pd

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))

RAW_CSV = ROOT / "Data" / "raw" / "india_ev_sales.csv"
CLEAN_CSV = ROOT / "Data" / "processed" / "india_ev_sales_cleaned.csv"
DDL_FILE = ROOT / "sql" / "create_tables.sql"
PBIP_ROOT = ROOT / "power bi" / "India_EV_Sales_Analytics_Premium"
RPT_DIR = PBIP_ROOT / "India_EV_Sales_Analytics_Premium.Report"
SM_DEF = PBIP_ROOT / "India_EV_Sales_Analytics_Premium.SemanticModel" / "definition"


class TestDatasetIntegrity(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.raw = pd.read_csv(RAW_CSV)
        cls.clean = pd.read_csv(CLEAN_CSV, parse_dates=["Date"])

    def test_row_counts_and_totals(self) -> None:
        self.assertEqual(len(self.raw), 96_845)
        self.assertEqual(len(self.clean), 96_845)
        self.assertEqual(int(self.raw["EV_Sales_Quantity"].sum()), 3_593_811)
        self.assertEqual(int(self.clean["EV_Sales_Quantity"].sum()), 3_593_811)

    def test_schema_and_no_nulls(self) -> None:
        expected_cols = [
            "Year",
            "Month",
            "Date",
            "Vehicle_Class",
            "Vehicle_Category",
            "Vehicle_Type",
            "State",
            "EV_Sales_Quantity",
            "Month_Number",
        ]
        self.assertEqual(list(self.clean.columns), expected_cols)
        self.assertEqual(int(self.clean.isna().sum().sum()), 0)

    def test_natural_grain_and_zero_negatives(self) -> None:
        self.assertEqual(int(self.clean.duplicated().sum()), 0)
        self.assertEqual(
            int(self.clean.duplicated(subset=["Date", "State", "Vehicle_Class"]).sum()),
            0,
        )
        self.assertEqual(int((self.clean["EV_Sales_Quantity"] < 0).sum()), 0)

    def test_time_coverage_and_jan_yoy(self) -> None:
        complete = self.clean[self.clean["Year"].between(2014, 2023)]
        self.assertEqual(int(complete["EV_Sales_Quantity"].sum()), 3_450_629)
        self.assertEqual(sorted(self.clean[self.clean["Year"] == 2024]["Month_Number"].unique().tolist()), [1])

        jan_23 = int(self.clean[(self.clean["Year"] == 2023) & (self.clean["Month_Number"] == 1)]["EV_Sales_Quantity"].sum())
        jan_24 = int(self.clean[(self.clean["Year"] == 2024) & (self.clean["Month_Number"] == 1)]["EV_Sales_Quantity"].sum())
        self.assertEqual(jan_23, 102_839)
        self.assertEqual(jan_24, 143_182)
        self.assertAlmostEqual((jan_24 - jan_23) / jan_23 * 100, 39.23, places=2)

    def test_sparsity_and_geography(self) -> None:
        zero_rows = int((self.clean["EV_Sales_Quantity"] == 0).sum())
        self.assertEqual(zero_rows, 82_783)
        self.assertAlmostEqual(zero_rows / len(self.clean) * 100, 85.48, places=2)
        self.assertEqual(int(self.clean["State"].nunique()), 34)

    def test_strict_vehicle_hierarchy(self) -> None:
        self.assertEqual(int(self.clean["Vehicle_Category"].nunique()), 5)
        self.assertEqual(int(self.clean["Vehicle_Type"].nunique()), 12)
        self.assertEqual(int(self.clean["Vehicle_Class"].nunique()), 73)
        self.assertEqual(int((self.clean.groupby("Vehicle_Class")["Vehicle_Type"].nunique() > 1).sum()), 0)
        self.assertEqual(int((self.clean.groupby("Vehicle_Type")["Vehicle_Category"].nunique() > 1).sum()), 0)


class TestSqlDdlSafety(unittest.TestCase):
    def test_ddl_is_non_destructive(self) -> None:
        ddl = DDL_FILE.read_text(encoding="utf-8")
        non_comment = "\n".join(line for line in ddl.splitlines() if not line.strip().startswith("--")).upper()
        self.assertIn("CREATE TABLE IF NOT EXISTS EV_SALES", non_comment)
        self.assertIn("PRIMARY KEY", non_comment)
        for keyword in ("DROP ", "TRUNCATE ", "DELETE "):
            self.assertNotIn(keyword, non_comment)


class TestPowerBiProject(unittest.TestCase):
    def test_all_json_and_platform_valid(self) -> None:
        for p in PBIP_ROOT.rglob("*"):
            if p.is_file() and (p.suffix in {".json", ".pbip", ".pbir", ".pbism"} or p.name == ".platform"):
                json.loads(p.read_text(encoding="utf-8"))

    def test_no_forbidden_visuals_or_overlaps(self) -> None:
        forbidden = {"stackedColumnChart", "stackedBarChart", "azureMap"}
        pages = json.loads((RPT_DIR / "definition" / "pages" / "pages.json").read_text(encoding="utf-8"))
        self.assertEqual(len(pages["pageOrder"]), 4)

        for pid in pages["pageOrder"]:
            pdir = RPT_DIR / "definition" / "pages" / pid
            pj = json.loads((pdir / "page.json").read_text(encoding="utf-8"))
            self.assertEqual((pj["width"], pj["height"]), (1280, 720))

            rects = []
            for vf in (pdir / "visuals").glob("*/visual.json"):
                vj = json.loads(vf.read_text(encoding="utf-8"))
                vt = vj["visual"]["visualType"]
                self.assertNotIn(vt, forbidden)
                pos = vj["position"]
                self.assertGreaterEqual(pos["x"], 0)
                self.assertGreaterEqual(pos["y"], 0)
                self.assertLessEqual(pos["x"] + pos["width"], 1280)
                self.assertLessEqual(pos["y"] + pos["height"], 720)
                rects.append((vf.parent.name, pos["x"], pos["y"], pos["x"] + pos["width"], pos["y"] + pos["height"]))

            for i in range(len(rects)):
                for j in range(i + 1, len(rects)):
                    a, b = rects[i], rects[j]
                    ox = min(a[3], b[3]) - max(a[1], b[1])
                    oy = min(a[4], b[4]) - max(a[2], b[2])
                    self.assertFalse(ox > 0 and oy > 0, f"Overlap on {pj['displayName']}: {a[0]} vs {b[0]}")

    def test_svgs_and_topojson(self) -> None:
        reg = RPT_DIR / "StaticResources" / "RegisteredResources"
        svgs = sorted(reg.glob("*.svg"))
        self.assertEqual(len(svgs), 4)
        for svg in svgs:
            self.assertEqual(ET.parse(svg).getroot().attrib["viewBox"], "0 0 1280 720")

        topo_files = sorted(reg.glob("india_states_topo*.json"))
        self.assertEqual(len(topo_files), 1)
        topo = json.loads(topo_files[0].read_text(encoding="utf-8"))
        self.assertEqual(list(topo["objects"].keys()), ["states"])
        self.assertEqual(len(topo["objects"]["states"]["geometries"]), 36)

        report = json.loads((RPT_DIR / "definition" / "report.json").read_text(encoding="utf-8"))
        for pkg in report.get("resourcePackages", []):
            if pkg.get("type") == "RegisteredResources":
                for item in pkg.get("items", []):
                    self.assertTrue((reg / item["path"]).is_file(), f"Missing registered resource: {item['path']}")

    def test_tmdl_unique_lineage_tags(self) -> None:
        tags = []
        for p in SM_DEF.rglob("*.tmdl"):
            tags.extend(re.findall(r"lineageTag:\s*([0-9a-f-]+)", p.read_text(encoding="utf-8")))
        self.assertGreater(len(tags), 0)
        self.assertEqual(len(tags), len(set(tags)))


if __name__ == "__main__":
    unittest.main()
