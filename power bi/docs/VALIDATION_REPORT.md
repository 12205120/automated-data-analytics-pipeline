# Validation Report — India EV Sales Analytics (Premium Dark Edition)

**Validation Date:** `2026-12-26`  
**Git Branch:** `feat/premium-powerbi-redesign`  
**Live Instance Verified:** Power BI Desktop `PID 13500` (`localhost:57857`, window: `India_EV_Sales_Analytics_Premium`)  
**MCP Connection Mode:** `@microsoft/powerbi-modeling-mcp@1.0.2` (`--readonly`, zero XMLA refreshes or writes attempted)

---

## Overall Status Summary

| Validation Category | Status | Summary |
| :--- | :---: | :--- |
| **1. Live DAX Reconciliation (KPIs, Years, Categories, Top 10 States)** | **PASS** | **100% exact match** across all tested measures vs `VALIDATION_CHECKLIST.md` & `src/validate_metrics.py`. |
| **2. Model Structure, Grain, Relationships & 3-Column `Dim_Vehicle` Join** | **PASS** | `96,845` rows, `0` duplicates, `0` nulls/orphans, `0` negative sales, `46` active / `27` zero-only classes. |
| **3. Analytical & Time-Basis Logic (Complete 2014–2023 vs Jan 2024)** | **PASS** | `2024` returns `BLANK()` on `[Annual EV Sales]` & `[Full-Year YoY Growth %]`; Jan YoY = **`+39.23%`**. |
| **4. PBIR Structural Checks, Patched `TopN` Filters & Sorting** | **PASS** | `74/74` visuals valid, `0` `SourceRef` issues, `0` empty textboxes, `0` missing titles; minor `2px` title/subtitle touch noted. |
| **5. Live Visual Pixel / Interactive QA (Maps, Fonts, Slicers, Cross-Filters)** | **MANUAL REQUIRED** | Antigravity has no native Windows GUI control/screenshot tool for `PBIDesktop.exe`; cannot claim rendered pixel verification. |
| **6. Final Save As `power bi/India_EV_Sales_Analytics_Premium.pbix`** | **PENDING MANUAL SAVE** | No headless CLI / MCP API exists to save `.pbip` → `.pbix`. Save via **File → Save As** after visual QA. |
| **7. Backup & Source Safety (No Overwrites / No Service Publish)** | **PASS** | Original PBIX (`CED2A605C383D0CA...`) and raw/cleaned CSVs untouched; nothing published to Power BI Service. |

---

## 1. Live DAX Reconciliation (Expected vs. Actual from Refreshed VertiPaq)

### 1.1 Headline KPIs

| Measure | Expected (`validate_metrics.py`) | Live Power BI Actual | Status |
| :--- | :---: | :---: | :---: |
| `[Total EV Sales]` | `3,593,811` | **`3,593,811`** | PASS |
| `[Annual EV Sales]` *(2014–2023 complete years)* | `3,450,629` | **`3,450,629`** | PASS |
| `[Monthly EV Sales]` *(all actual months)* | `3,593,811` | **`3,593,811`** | PASS |
| `[Avg Monthly EV Sales]` *(121 months)* | `29,700.92` | **`29,700.917355`** | PASS |
| `[Jan 2023 EV Sales]` | `102,839` | **`102,839`** | PASS |
| `[Jan 2024 EV Sales]` *(partial 2024)* | `143,182` | **`143,182`** | PASS |
| `[January YoY Growth]` | `+40,343` | **`40,343`** | PASS |
| `[January YoY Growth %]` | `+39.23%` | **`0.3922928` (`+39.23%`)** | PASS |
| `[Total Records]` | `96,845` | **`96,845`** | PASS |
| `[Active Sales Records]` *(>0)* | `14,062` | **`14,062`** | PASS |
| `[Zero Sales Records]` *(=0)* | `82,783` | **`82,783`** | PASS |
| `[Zero Sales %]` | `85.48%` | **`0.8547989` (`85.48%`)** | PASS |
| `[Active Vehicle Classes]` | `46` *(of 73)* | **`46`** | PASS |
| `[Total States Covered]` | `34` | **`34`** | PASS |
| `[States Above 100K]` | `11` | **`11`** | PASS |
| `[Avg Sales per Active Record]` | `255.57` | **`255.56898`** | PASS |
| `[Peak Single-Record Sales]` | `20,584` | **`20,584`** | PASS |
| `[CAGR 2014-2023]` | `+104.94%` | **`1.0493576` (`+104.94%`)** | PASS |
| `[Top 5 States Share %]` | `54.15%` | **`0.5415471` (`54.15%`)** | PASS |
| `[Leading State Label]` | `Uttar Pradesh` | **`Uttar Pradesh`** | PASS |
| `[Leading Category Label]` | `2-Wheelers` | **`2-Wheelers`** | PASS |
| `[Jan YoY Color]` | `#14B8A6` | **`#14B8A6`** | PASS |
| Peak Month | `May 2023` (`158,131`) | **`May 2023` (`158,131`)** | PASS |
| Lowest Month | `Jun 2014` (`149`) | **`Jun 2014` (`149`)** | PASS |
| `[Sales by Vehicle Category]` (total ctx) | `3,593,811` | **`3,593,811`** | PASS |
| `[Sales by State]` (total ctx) | `3,593,811` | **`3,593,811`** | PASS |
| `[Rolling 12M EV Sales]` (ending Jan 2024) | — | **`1,565,522`** | PASS (non-BLANK) |
| `[MoM Growth %]` (Jan 2024 vs Dec 2023) | — | **`+1.52%`** (`0.015238`) | PASS (non-BLANK) |

### 1.2 Annual EV Sales & Full-Year YoY % (2014–2024)

| Year | `Is_Complete_Year` | `[Total EV Sales]` | `[Annual EV Sales]` | `[Prior Complete Year Sales]` | `[Full-Year YoY Growth %]` | Status |
| :---: | :---: | ---: | ---: | ---: | ---: | :---: |
| 2014 | `True` | `2,392` | `2,392` | `BLANK` | `BLANK` | PASS |
| 2015 | `True` | `7,805` | `7,805` | `2,392` | `+226.30%` | PASS |
| 2016 | `True` | `49,855` | `49,855` | `7,805` | `+538.76%` | PASS |
| 2017 | `True` | `87,420` | `87,420` | `49,855` | `+75.35%` | PASS |
| 2018 | `True` | `130,254` | `130,254` | `87,420` | `+49.00%` | PASS |
| 2019 | `True` | `166,819` | `166,819` | `130,254` | `+28.07%` | PASS |
| 2020 | `True` | `124,684` | `124,684` | `166,819` | `-25.26%` | PASS |
| 2021 | `True` | `331,498` | `331,498` | `124,684` | `+165.87%` | PASS |
| 2022 | `True` | `1,024,723` | `1,024,723` | `331,498` | `+209.12%` | PASS |
| 2023 | `True` | `1,525,179` | `1,525,179` | `1,024,723` | `+48.84%` | PASS |
| **2024** | **`False`** | **`143,182`** | **`BLANK`** | **`BLANK`** | **`BLANK`** | **PASS** |

### 1.3 Vehicle Categories & Like-for-Like Jan YoY

| Category | Total Sales | Share % | Jan 2023 | Jan 2024 | Jan YoY % | Active Classes | Status |
| :--- | ---: | ---: | ---: | ---: | ---: | :---: | :---: |
| `2-Wheelers` | `1,808,105` | `50.31%` | `64,678` | `81,343` | `+25.77%` | `5` | PASS |
| `3-Wheelers` | `1,620,310` | `45.09%` | `34,493` | `52,922` | `+53.43%` | `5` | PASS |
| `4-Wheelers` | `149,775` | `4.17%` | `3,438` | `7,968` | `+131.76%` | `3` | PASS |
| `Others` | `8,612` | `0.24%` | `91` | `443` | `+386.81%` | `30` | PASS |
| `Bus` | `7,009` | `0.20%` | `139` | `506` | `+264.03%` | `3` | PASS |

### 1.4 Top 10 States & Like-for-Like Jan YoY

| Rank | State | Total Sales | Share % | Jan 2023 | Jan 2024 | Jan YoY % | Status |
| :---: | :--- | ---: | ---: | ---: | ---: | ---: | :---: |
| 1 | `Uttar Pradesh` | `732,074` | `20.37%` | `16,797` | `27,833` | `+65.70%` | PASS |
| 2 | `Maharashtra` | `401,535` | `11.17%` | `15,450` | `18,745` | `+21.33%` | PASS |
| 3 | `Karnataka` | `315,498` | `8.78%` | `11,016` | `14,191` | `+28.82%` | PASS |
| 4 | `Delhi` | `268,538` | `7.47%` | `5,576` | `7,067` | `+26.74%` | PASS |
| 5 | `Rajasthan` | `228,573` | `6.36%` | `6,419` | `7,435` | `+15.83%` | PASS |
| 6 | `Bihar` | `213,465` | `5.94%` | `5,022` | `8,375` | `+66.77%` | PASS |
| 7 | `Tamil Nadu` | `206,902` | `5.76%` | `5,829` | `8,715` | `+49.51%` | PASS |
| 8 | `Gujarat` | `176,713` | `4.92%` | `6,387` | `6,288` | `-1.55%` | PASS |
| 9 | `Assam` | `151,917` | `4.23%` | `3,492` | `4,262` | `+22.05%` | PASS |
| 10 | `Kerala` | `133,246` | `3.71%` | `5,223` | `7,790` | `+49.15%` | PASS |

---

## 2. Relationship, Grain & Data-Integrity Checks (Live VertiPaq)

| Check | Result | Status |
| :--- | :---: | :---: |
| `Fact_EV_Sales` row count | `96,845` | PASS |
| Distinct `(Date, State_Key, Vehicle_Key)` grain | `96,845` (`0` duplicates) | PASS |
| `Dim_Date` row count | `4,018` (daily `2014-01-01` – `2024-12-31`) | PASS |
| `Dim_Geography` row count | `34` States/UTs | PASS |
| `Dim_Vehicle` row count | `73` (`46` active / `27` zero-sales only) | PASS |
| `NULL` / `BLANK` FK counts (`State_Key`, `Vehicle_Key`, `Date`) | `0`, `0`, `0` | PASS |
| Orphaned dimension lookups (`RELATED(...)` check) | `0`, `0`, `0` | PASS |
| Negative `EV_Sales_Quantity` rows | `0` | PASS |
| 3-column `Dim_Vehicle` join (`Vehicle_Category`, `Vehicle_Type`, `Vehicle_Class`) | Exact 1:1 match, `0` fan-out, `0` orphans | PASS |

---

## 3. Four-Page PBIR Structural Audit & Visual QA Status

| Page | Visuals | PBIR Structure / Refs / TopN | Empty Textboxes | Missing Titles | Overlap Check | Live Pixel / Interaction QA |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **1. India EV Market Overview** | `19` | PASS (`TopN` patched) | `0` | `0` | 1 minor `2px` title/subtitle touch | **MANUAL CHECK REQUIRED** |
| **2. Geographic Intelligence** | `18` | PASS (`2 TopN` patched) | `0` | `0` | 1 minor `2px` title/subtitle touch | **MANUAL CHECK REQUIRED** |
| **3. Vehicle Intelligence** | `18` | PASS | `0` | `0` | 1 minor `2px` title/subtitle touch | **MANUAL CHECK REQUIRED** |
| **4. Growth & Market Trends** | `19` | PASS | `0` | `0` | 1 minor `2px` title/subtitle touch | **MANUAL CHECK REQUIRED** |

---

## 4. Remaining Warnings & Limitations

1. **Manual visual QA required:** Antigravity cannot capture screenshots or click inside Power BI Desktop (`PBIDesktop.exe`). Please visually confirm across all 4 pages:
   - Azure Maps dark tiles & `State_Map_Name` geocoding (noting `Telangana` & `Lakshadweep` are absent from the source CSV).
   - No `rewriteOrderBy` popup on Page 1 or Page 2 after refresh.
   - Dark navy / electric blue / teal contrast, readable fonts, synced slicers, and nav buttons.
   - Optional polish: apply conditional background color scale (`#0F1A2E` → `#1D4ED8` → `#14B8A6`) on the Page 4 seasonality matrix (`pivotTable`) inside Desktop.
2. **Minor `2px` bounding-box touch:** On all 4 pages, the header title `textbox` (`y=16, h=42 → bottom=58`) overlaps the dynamic `[Period Subtitle]` `cardVisual` (`y=56`) by `2px` vertically (cosmetic only; no text collision).
3. **Final `.pbix` save pending manual step:** Power BI Desktop provides no headless CLI / MCP command to serialize `.pbip` → `.pbix`. Once visual QA passes, run **File → Save As** inside Power BI Desktop to save over `power bi/India_EV_Sales_Analytics_Premium.pbix` (currently still the untouched backup copy matching SHA-256 `CED2A605C383D0CA...`).
4. **Source data caveats preserved transparently:**
   - `2024` contains **January only** (excluded from annual totals and full-year YoY).
   - `85.48%` of rows (`82,783`) are zero-sales records; `27` of `73` vehicle classes never sold.
   - `Telangana` & `Lakshadweep` absent; `Ladakh` lacks `2020-05`, `Puducherry` lacks `2020-04`.

---

## 5. Files Changed & Preservation Verification

- **Patched during `rewriteOrderBy` & join fix (5 files):**
  - `power bi/India_EV_Sales_Analytics_Premium/.../10000000000000000001/visuals/27a28856a59f507e95b0/visual.json`
  - `power bi/India_EV_Sales_Analytics_Premium/.../10000000000000000002/visuals/780c68a6f39050f38d6f/visual.json`
  - `power bi/India_EV_Sales_Analytics_Premium/.../10000000000000000002/visuals/e8c2bc94d20a5f4ba7a1/visual.json`
  - `power bi/power_query/Fact_EV_Sales.pq`
  - `power bi/India_EV_Sales_Analytics_Premium/.../tables/Fact_EV_Sales.tmdl`
- **Added in this step:** `power bi/docs/VALIDATION_REPORT.md`
- **Untouched & Verified:**
  - `power bi/India_EV_Sales_Analytics.pbix` (SHA-256: `CED2A605C383D0CAB3CA7DD1A503E4D706ED5B95D46EFEBED8F816D7A549E74D`)
  - `power bi/India_EV_Sales_Analytics_Premium.pbix` *(untouched backup copy left **unstaged** from Git commit so a duplicate of the original PBIX is not committed as finalized; overwrite via **File → Save As** inside Power BI Desktop after visual QA)*
  - `Data/raw/india_ev_sales.csv` (`6,641,219` bytes)
  - `Data/processed/india_ev_sales_cleaned.csv` (`6,859,093` bytes)
  - Nothing published to Power BI Service.
