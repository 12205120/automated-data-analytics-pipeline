# Automated Data Analytics Pipeline — India EV Sales (2014–Jan 2024)

<p>
  <img src="https://img.shields.io/badge/Python-0D1629?style=flat-square&logo=python&logoColor=38BDF8" alt="Python" />
  <img src="https://img.shields.io/badge/MySQL-0D1629?style=flat-square&logo=mysql&logoColor=3B82F6" alt="MySQL" />
  <img src="https://img.shields.io/badge/Power%20BI-0D1629?style=flat-square&logo=chartdotjs&logoColor=14B8A6" alt="Power BI" />
</p>

## Project Overview

An end-to-end **data analytics and ETL pipeline** analysing **India's electric vehicle (EV) sales from January 2014 through January 2024**. The pipeline extracts raw CSV records, runs profiling and validation checks with Python and Pandas, loads the cleaned dataset transactionally into **MySQL** via SQLAlchemy/PyMySQL, executes **8 analytical SQL queries**, and powers a **4-page dark-theme Power BI Star Schema dashboard**.

> **Important Time-Coverage Note:** Full calendar years span **2014–2023** (12 months each; **3,450,629** total sales). **2024 contains January only** (860 rows; **143,182** sales). Annual trend visuals and YoY growth exclude partial 2024; January 2024 is compared like-for-like against January 2023 (**102,839** → **143,182**, **+39.23%**).

## Architecture & Pipeline Workflow

```mermaid
flowchart LR
    A[Raw CSV<br/>india_ev_sales.csv<br/>96,845 rows] --> B[Inspect & Profile<br/>inspect_data.py<br/>profile_data.py]
    B --> C[Transform & Validate<br/>etl_pipeline.py / clean_data.py<br/>types, dates, checks]
    C --> D[Processed CSV<br/>india_ev_sales_cleaned.csv]
    C --> E[(MySQL<br/>ev_analytics.ev_sales<br/>chunked transaction)]
    C --> L[Audit Log<br/>logs/pipeline.log]
    E --> F[SQL Analytics<br/>create_tables.sql &<br/>analysis_queries.sql]
    D --> G[Power BI Star Schema<br/>India_EV_Sales_Analytics_Premium.pbix<br/>CSV now / MySQL-ready]
    E -. future switch .-> G
    D --> V[Reconciliation<br/>src/validate_metrics.py]
```

## Module & Asset Breakdown

| Path | Purpose |
| :--- | :--- |
| `src/inspect_data.py` | Displays first 5 rows, shape, columns, `df.info()`, missing values, and exact duplicate count. |
| `src/profile_data.py` | Runs **10 data quality checks**: invalid dates (`%d-%m-%Y`), year-vs-date mismatches, year range, unique months, state count, vehicle categories/types, sales summary stats, negative count, and zero count. |
| `src/clean_data.py` | Trims whitespace, converts numeric & datetime types, standardises month names to `Month_Number`, and writes `Data/processed/india_ev_sales_cleaned.csv`. |
| `src/load_to_mysql.py` | Prompts securely for MySQL root password (`getpass`), verifies connectivity, guards against duplicate loads, and loads records into MySQL. |
| `src/etl_pipeline.py` | Consolidated end-to-end runner with validation, sorting, CSV export, `logs/pipeline.log` logging, and transactional MySQL loading (`chunksize=1000`, `method="multi"`). |
| `src/validate_metrics.py` | Read-only Python reconciliation script calculating exact expected values for every Power BI DAX measure. |
| `sql/create_tables.sql` | Non-destructive MySQL DDL (`ev_sales` table with PK `(Date, State, Vehicle_Class)`, checks, indexes) plus optional views (`vw_ev_sales_complete_years`, `vw_ev_sales_jan_yoy`). |
| `sql/analysis_queries.sql` | 8 analytical queries: KPI summary, yearly sales, monthly trend, state ranking, category totals, type totals, year-by-category trends, and zero- vs. positive-sales counts. |
| `power bi/India_EV_Sales_Analytics.pbix` | Original baseline PBIX (preserved untouched as backup). |
| `power bi/India_EV_Sales_Analytics_Premium.pbix` | Working copy reserved for the dark-theme Star Schema redesign authored in Power BI Desktop. |
| `power bi/theme/india_ev_dark_theme.json` | Custom dark navy (`#070D19`), electric blue (`#38BDF8`), and teal (`#14B8A6`) Power BI theme. |
| `power bi/power_query/*.pq` | Parameterized Power Query M scripts (`CSV` default, 1-parameter switch to `MySQL`) for Star Schema (`Fact_EV_Sales`, `Dim_Date`, `Dim_Geography`, `Dim_Vehicle`). |
| `power bi/dax/measures.dax` | Organized DAX measure library including safe full-year YoY and like-for-like January YoY comparison. |
| `power bi/backgrounds/*.svg` | Four `1920×1080` dark-theme canvas backgrounds for consistent grid layout and left navigation rail. |
| `power bi/docs/` | `DATA_MODEL_SPEC.md`, `BUILD_GUIDE.md`, and `VALIDATION_CHECKLIST.md`. |

## Dataset Summary (Verified)

| Attribute | Details |
| :--- | :--- |
| Total records | **96,845** (natural grain: `Date`, `State`, `Vehicle_Class`) |
| Total EV sales | **3,593,811** (2014–2023: **3,450,629** · Jan 2024: **143,182**) |
| Analysis period | `2014-01-01` – `2024-01-01` (121 months; **2024 is Jan only**) |
| Geography | **34** States/UTs (`Telangana` and `Lakshadweep` absent from source; `Ladakh` missing `2020-05`, `Puducherry` missing `2020-04`) |
| Vehicle hierarchy | **5** Categories → **12** Types → **73** Classes (**46** active, **27** zero-sales-only) |
| Data quality | Zero missing values, zero exact or business-key duplicates, zero negatives; **82,783** zero-sales rows (**85.48%**) retained |

## Dashboard Pages (Premium Redesign)

1. **India EV Market Overview** — Executive KPIs, full-year trend (2014–2023), separate Jan 2024 callout, category mix, and top states.
2. **Geographic Intelligence** — India map (`State_Map_Name` + Sales bubble size), Top/Bottom states, category mix by state, and performance matrix.
3. **Vehicle Intelligence** — Category → Type → Class decomposition/treemap, `Vehicle_Type` bars, annual share stack, and active/core class matrix.
4. **Growth & Market Trends** — CAGR (2014–2023), full-year YoY combo chart, like-for-like Jan 2023 vs Jan 2024 comparison, seasonality heatmap, and data-quality panel.

## Technologies Used

- **Language:** Python
- **Data Processing:** Pandas, NumPy, OpenPyXL
- **Database & ORM:** MySQL, SQL, SQLAlchemy, PyMySQL
- **Visualisation:** Power BI (Star Schema, DAX, Power Query M, Custom JSON Theme, SVG Backgrounds)
- **Tooling:** Git, GitHub, Python `logging`, `getpass`, `pathlib`

## Project Structure

```text
Automated-Data-Analytics-Pipeline/
├── Data/
│   ├── raw/
│   │   └── india_ev_sales.csv
│   └── processed/
│       └── india_ev_sales_cleaned.csv
├── logs/
│   └── pipeline.log
├── Notebooks/
├── power bi/
│   ├── India_EV_Sales_Analytics.pbix           (untouched backup)
│   ├── India_EV_Sales_Analytics_Premium.pbix   (working copy for redesign)
│   ├── backgrounds/                            (4 SVG 1920x1080 canvases)
│   ├── dax/
│   │   └── measures.dax
│   ├── docs/
│   │   ├── BUILD_GUIDE.md
│   │   ├── DATA_MODEL_SPEC.md
│   │   └── VALIDATION_CHECKLIST.md
│   ├── power_query/                            (parameterized M scripts)
│   └── theme/
│       └── india_ev_dark_theme.json
├── sql/
│   ├── analysis_queries.sql
│   └── create_tables.sql
├── src/
│   ├── inspect_data.py
│   ├── profile_data.py
│   ├── clean_data.py
│   ├── load_to_mysql.py
│   ├── etl_pipeline.py
│   └── validate_metrics.py
├── requirements.txt
└── README.md
```

## Installation & Execution

1. Create and activate a virtual environment:
   ```powershell
   python -m venv .venv
   .venv\Scripts\Activate.ps1
   pip install -r requirements.txt
   ```
2. Run read-only profiling or metric validation (works from any directory):
   ```powershell
   python src/inspect_data.py
   python src/profile_data.py
   python src/validate_metrics.py
   ```
3. *(Optional)* Initialize MySQL schema non-destructively using `sql/create_tables.sql`, then run `python src/etl_pipeline.py` (when loading into an empty `ev_sales` table).
4. Open Power BI Desktop and follow `power bi/docs/BUILD_GUIDE.md` to complete `power bi/India_EV_Sales_Analytics_Premium.pbix`.

## Author

**Shaik Rameez** — [GitHub @12205120](https://github.com/12205120) · [LinkedIn](https://www.linkedin.com/in/rameez15)
