# Academic Project Report: Automated Data Analytics Pipeline — India EV Sales Analytics (2014–Jan 2024)

## 1. Research Background & Problem Statement
Electric vehicle (EV) adoption in India has expanded across multiple vehicle segments—especially two-wheelers and three-wheelers—over the decade spanning 2014 to early 2024. However, raw multi-year administrative sales datasets commonly exhibit inconsistent formatting, high zero-sales sparsity, non-standardized category labels, partial trailing calendar years, and missing regional observations. Without disciplined ETL engineering, relational modeling, and transparent time-comparison logic, descriptive reporting risks presenting distorted growth rates (such as comparing a partial year against a full preceding year) or diluted summary averages.

## 2. Project Objectives
1. Inspect, profile, clean, and validate India EV sales records (`96,845` rows) through a repeatable Python ETL pipeline.
2. Persist curated data in a non-destructive MySQL relational schema (`ev_analytics.ev_sales`) with analytical SQL queries.
3. Architect a clean Power BI Star Schema (`TMDL`) separating semantic modeling from modular report definitions (`PBIR`).
4. Deliver a dark-theme, four-page widescreen (`1280 × 720`) executive dashboard enforcing accurate complete-year (`2014–2023`) vs. partial-year (`Jan 2024`) comparisons and offline geospatial visualization (`Shape Map`).
5. Reconcile every dashboard KPI independently using Python (`src/validate_metrics.py`, `tests/test_pipeline.py`) and live DAX queries via read-only MCP tooling.

## 3. Data Source & Scope
- **Coverage:** January 2014 – January 2024 (`121` monthly periods; `2014`–`2023` complete, `2024` contains January only).
- **Geography:** `34` States and Union Territories (`Telangana` and `Lakshadweep` are absent from the source file).
- **Vehicle Taxonomy:** `5` Categories → `12` Types → `73` Vehicle Classes (`46` recorded positive sales; `27` recorded zero sales throughout).
- **Natural Grain:** `(Date, State, Vehicle_Class)` — strictly unique across all `96,845` observations.
- **Note on Redistribution / Attribution:** Refer to the original dataset source documentation prior to commercial redistribution. No external manufacturer/OEM, pricing, revenue, ICE vehicle baseline, subsidy, or charging-infrastructure variables are included in this dataset.

## 4. Data Preparation & Validation Methodology
- Python (`pandas`, `numpy`) scripts handle inspection (`src/inspect_data.py`), 10-point quality profiling (`src/profile_data.py`), transformation & validation (`src/clean_data.py`, `src/etl_pipeline.py`), MySQL transactional loading (`src/load_to_mysql.py`, `etl_pipeline.py`), and independent metric reconciliation (`src/validate_metrics.py`).
- Key transformations preserve source keys, strip whitespace, parse `%d-%m-%Y` dates to ISO `YYYY-MM-DD`, normalize `Month` labels, derive `Month_Number` (`1`–`12`), and enforce zero nulls, zero invalid months, zero negative quantities, and zero year–date mismatches.
- Automated regression checks live in `tests/test_pipeline.py` (Python stdlib `unittest`) and execute in GitHub Actions (`.github/workflows/ci.yml`).

## 5. Database Schema & Star Schema Design
- **MySQL (`sql/create_tables.sql`):** Non-destructive `CREATE TABLE IF NOT EXISTS ev_sales` with composite `PRIMARY KEY (Date, State, Vehicle_Class)`, `CHECK` constraints (`Month_Number BETWEEN 1 AND 12`, year/month agreement with `Date`), analytical indexes, and two read-only helper views (`vw_ev_sales_complete_years`, `vw_ev_sales_jan_yoy`).
- **Power BI Star Schema (`TMDL`):** `Fact_EV_Sales` (`96,845` rows) linked via active `1:*` single-direction relationships to `Dim_Date` (`4,018` daily rows, marked as Date Table), `Dim_Geography` (`34` rows), and `Dim_Vehicle` (`73` rows, joined using the verified 3-column composite key `Vehicle_Category`, `Vehicle_Type`, `Vehicle_Class`).

## 6. Key Descriptive Findings (Verified from Source Data)
*All figures below are purely descriptive summaries reconciled between Python and live Power BI DAX (`3,593,811` total units across `96,845` records); no causal claims or forecasts are asserted.*

- **Overall Volume:** `3,593,811` EV units (`2014–2023` complete years: **`3,450,629`**; `Jan 2024` partial: **`143,182`**).
- **Annual Progression (`2014–2023` complete years):** Grew from `2,392` units (`2014`) to `1,525,179` units (`2023`), representing a 9-interval CAGR of **`+104.94%`**. A contraction occurred in **`2020`** (`124,684` vs. `166,819` in `2019`, **`-25.26%`**), followed by expansion in `2021` (`331,498`, `+165.87%`), `2022` (`1,024,723`, `+209.12%`), and `2023` (`1,525,179`, `+48.84%`).
- **Like-for-Like January 2024 Comparison:** Comparing partial `2024` against full-year `2023` would produce a misleading **`-90.61%`** decline. Comparing **January 2024 (`143,182`) vs. January 2023 (`102,839`)** yields **`+40,343` units (`+39.23%`)**.
- **Category Concentration:** `2-Wheelers` (`1,808,105`, **`50.31%`**) and `3-Wheelers` (`1,620,310`, **`45.09%`**) together account for **`95.40%`** of all recorded EV units; `4-Wheelers` represent `149,775` (`4.17%`), `Others` `8,612` (`0.24%`), and `Bus` `7,009` (`0.20%`).
- **Geographic Concentration:** Top 5 States/UTs — `Uttar Pradesh` (`732,074`, `20.37%`), `Maharashtra` (`401,535`, `11.17%`), `Karnataka` (`315,498`, `8.78%`), `Delhi` (`268,538`, `7.47%`), and `Rajasthan` (`228,573`, `6.36%`) — account for **`54.15%`** of total recorded EV sales (`Top 10`: **`78.70%`**). `11` States/UTs exceed `100,000` lifetime units.
- **Peak Observations:** Peak month was **`May 2023` (`158,131` units)**; lowest month was **`June 2014` (`149` units)**. Peak single record was `20,584` units (`e-rickshaw(p)`, Uttar Pradesh, `Aug 2023`).
- **Panel Sparsity:** **`82,783` of `96,845` rows (`85.48%`)** record zero sales. Active-record mean is **`255.57`** (median **`12.00`**), vs. overall zero-diluted mean **`37.11`** (median **`0`**).

## 7. Limitations & Threats to Interpretation
1. **Incomplete 2024:** Only January 2024 is present; full-year 2024 trends cannot be inferred.
2. **Absent Geographies & Isolated Month Gaps:** `Telangana` and `Lakshadweep` are absent entirely; `Ladakh` (`2020-05`) and `Puducherry` (`2020-04`) each lack one month. Missing data must never be conflated with zero sales.
3. **No Total Vehicle Denominator:** Without total ICE + EV registrations, EV *penetration share* cannot be computed.
4. **No Monetary or OEM Attributes:** Revenue, average selling price, subsidies, and manufacturer market share lie outside this dataset.
5. **Descriptive Scope Only:** Temporal trends do not establish causal drivers (policy, fuel prices, supply chains, etc.) without external covariates.
6. **Desktop-Side Artifacts:** Final binary `.pbix` serialization and visual PNG screenshots require Power BI Desktop UI steps; the version-controlled source of truth is the PBIP/PBIR/TMDL project.

## 8. Future Research Opportunities
- Integrate monthly ICE registration baselines to compute true state-level EV penetration percentages.
- Append complete 2024–2026 monthly records to evaluate post-January 2024 trajectory.
- Enrich with state-level policy/subsidy timelines, charging-infrastructure density, and population data for causal or panel-regression modeling.
- Refactor `src/etl_pipeline.py` to read `.env` configuration and support idempotent upsert reloads.

## 9. Attribution
- **Author:** Shaik Rameez ([GitHub @12205120](https://github.com/12205120))
- **India State/UT TopoJSON Boundary Source:** Open-source `udit-001/india-maps-data` (`topojson/india.json`, extracted to 36 states/UTs).
