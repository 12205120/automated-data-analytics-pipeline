# Power BI Dashboard Guide

## 1. Opening the Premium PBIP Project
1. Install a modern release of **Power BI Desktop** (supports PBIP, PBIR, and TMDL).
2. Open:
   ```text
   power bi/India_EV_Sales_Analytics_Premium/India_EV_Sales_Analytics_Premium.pbip
   ```
3. **If cloning onto a different machine/folder:** go to **Home → Transform data → Edit parameters** and update **`p_CsvFilePath`** to point to your local copy of `Data/processed/india_ev_sales_cleaned.csv`.
4. Click **Home → Refresh**.
5. *(Optional future switch to MySQL)*: populate `ev_analytics.ev_sales` via `sql/create_tables.sql` and `src/etl_pipeline.py`, then change **`p_SourceMode`** from `"CSV"` to `"MySQL"`.

## 2. Four Widescreen Pages (`1280 × 720`, `FitToPage`, Dark Theme)

| Page | Purpose | Key Visuals |
| :--- | :--- | :--- |
| **1. India EV Market Overview** | Executive headline snapshot | 5 KPI cards (separate Jan 2024 card highlighted teal), Annual EV Sales & YoY % combo (`2014–2023`), Category Donut, Top 8 States Bar, Annual EV Sales by Category (`columnChart`, `2014–2023`). |
| **2. Geographic Intelligence** | State/UT concentration & mix | 4 KPI cards, **Offline India Shape Map** (`india_states_topo.json`, zero cloud calls), Top 10 States Bar, 100% Category Mix Bar, State Scorecard Table (with like-for-like Jan YoY). |
| **3. Vehicle Intelligence** | Category → Type → Class deep dive | 4 KPI cards, Treemap (`Category → Vehicle Type`), Vehicle Type Bar, Annual Category Share (`2014–2023`), 73-Class Detail Table. |
| **4. Growth & Market Trends** | Velocity, seasonality & data transparency | 4 KPI cards (`CAGR 2014–2023`, `Peak Single Record`, `Jan 2024`, `Jan YoY %`), Full-Year Combo (`2014–2023`), Jan 2023 vs Jan 2024 Bar by Category, Monthly Matrix (`2014–2024`), Monthly Trajectory (`2020–2024`), Data Coverage Notes. |

## 3. Global Synced Slicers & Offline Shape Map Note
- All 4 pages share 3 synced dropdown slicers: **`YEAR`**, **`REGION`**, and **`CATEGORY`**.
- The **Shape Map** on Page 2 uses the bundled offline file `StaticResources/RegisteredResources/india_states_topo.json` (no Azure Maps / tenant boundary error). If Power BI Desktop ever prompts to select the custom map file: **Format → Map settings → Map type → Custom map → Add a map type** → select `india_states_topo.json`. Set **Fill colors** Minimum `#0F2744` / Maximum `#14B8A6` for dark navy → teal intensity.
- **Saving `.pbix` & exporting screenshots:** Use **File → Save As** to update `power bi/India_EV_Sales_Analytics_Premium.pbix` (never overwrite the original `India_EV_Sales_Analytics.pbix`). To populate portfolio screenshots, export each page at `1280×720` via **File → Export → Export to PDF** (or Windows Snipping Tool / `Win+Shift+S`) and save under `screenshots/`.
