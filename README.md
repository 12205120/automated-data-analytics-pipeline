# Automated Data Analytics Pipeline — India EV Sales Analytics (2014–Jan 2024)

<p>
  <img src="https://img.shields.io/badge/Python-3.12%2B-0D1629?style=flat-square&logo=python&logoColor=38BDF8" alt="Python" />
  <img src="https://img.shields.io/badge/Pandas%20%26%20NumPy-ETL-0D1629?style=flat-square&logo=pandas&logoColor=38BDF8" alt="Pandas & NumPy" />
  <img src="https://img.shields.io/badge/MySQL-8.0-0D1629?style=flat-square&logo=mysql&logoColor=3B82F6" alt="MySQL" />
  <img src="https://img.shields.io/badge/Power%20BI-PBIP%20%7C%20TMDL%20%7C%20PBIR-0D1629?style=flat-square&logo=chartdotjs&logoColor=14B8A6" alt="Power BI" />
</p>

An end-to-end **data analytics, ETL, SQL, and Business Intelligence portfolio project** analyzing **96,845 Indian electric vehicle (EV) sales records** (**3,593,811 units**) across **34 States/UTs** and **73 vehicle classes** from **January 2014 through January 2024**.

> **Time-Coverage Transparency:** Complete calendar years cover **2014–2023** (`120` full months, **`3,450,629` units**). **2024 contains January only** (`860` rows, **`143,182` units**). Annual trend charts and full-year YoY exclude partial 2024; January 2024 is compared like-for-like against January 2023 (`102,839` → `143,182`, **`+39.23%`**).

---

## Dashboard Preview (4-Page Dark-Theme Power BI Design)

Genuine `16:9` screenshots captured directly from Power BI Desktop (`1380 × 776`, no mockups, slicers set to **All**):

### 1. India EV Market Overview
![India EV Market Overview](screenshots/linkedin/01-india-ev-market-overview.png)

### 2. Growth & Market Trends
![Growth & Market Trends](screenshots/linkedin/02-growth-and-market-trends.png)

### 3. Geographic Intelligence
![Geographic Intelligence](screenshots/linkedin/03-geographic-intelligence.png)

### 4. Vehicle Intelligence
![Vehicle Intelligence](screenshots/linkedin/04-vehicle-intelligence.png)

| # | Page | Purpose & Key Components |
| :-: | :--- | :--- |
| **1** | **India EV Market Overview** | 5 KPI cards (with separate Jan 2024 callout), Annual Sales & YoY % combo (`2014–2023`), Category Mix Donut, Top 8 States Bar, Annual Category Stacked Column (`columnChart`). |
| **2** | **Growth & Market Trends** | 4 KPI cards (`CAGR 2014–2023`, `Peak Single Record`, `Jan 2024`, `Jan YoY %`), Full-Year Combo (`2014–2023`), Jan 2023 vs Jan 2024 Bar by Category, Monthly Matrix (`2014–2024`), Monthly Trajectory (`2020–2024`), Data Coverage Notes. |
| **3** | **Geographic Intelligence** | 4 KPI cards, **Offline India Shape Map** (`36`-state TopoJSON, zero external API calls / no Azure Maps tenant restriction), Top 10 States Bar, 100% Category Mix Bar, State Performance Scorecard. |
| **4** | **Vehicle Intelligence** | 4 KPI cards, Sales Composition Treemap (`Category → Vehicle Type`), Vehicle Type Bar, Annual Category Share (`2014–2023`), 73-Class Detail Table. |

---

## Architecture

```mermaid
flowchart LR
    A["Raw CSV<br/>india_ev_sales.csv<br/>96,845 rows"] --> B["Python QA & ETL<br/>inspect / profile / clean<br/>etl_pipeline.py"]
    B --> C["Cleaned CSV<br/>india_ev_sales_cleaned.csv<br/>9 cols | ISO dates"]
    B --> D[("MySQL<br/>ev_analytics.ev_sales<br/>non-destructive DDL")]
    C --> E["Power Query Staging<br/>p_SourceMode = CSV | MySQL"]
    D -. "1-parameter switch" .-> E
    E --> F["Star Schema (TMDL)<br/>Fact + 3 Dims + 34 DAX"]
    F --> G["PBIR Report<br/>4 Pages | 1280×720<br/>Offline Shape Map"]
    C --> H["CI & Reconciliation<br/>tests/test_pipeline.py<br/>src/validate_metrics.py"]
```

---

## Key Verified Findings *(Descriptive Analysis Only)*

| Metric | Verified Value | Notes |
| :--- | :---: | :--- |
| **Total EV Sales** | **`3,593,811`** | `2014-01` – `2024-01` (`121` months) |
| **Complete Years (2014–2023)** | **`3,450,629`** | `10` full years (`2023` peak: `1,525,179`, `+48.84%` YoY) |
| **CAGR (2014–2023)** | **`+104.94%`** | `9` complete annual intervals (`2,392` → `1,525,179`) |
| **Jan 2024 vs Jan 2023** | **`143,182` vs `102,839`** | **`+40,343` units (`+39.23%`)** like-for-like |
| **2-Wheelers & 3-Wheelers** | **`50.31%` & `45.09%`** | **`95.40%`** combined (`4W`: `4.17%`, `Others`: `0.24%`, `Bus`: `0.20%`) |
| **Top 5 States Share** | **`54.15%`** | UP (`20.37%`), MH (`11.17%`), KA (`8.78%`), DL (`7.47%`), RJ (`6.36%`) |
| **Zero-Sales Sparsity** | **`82,783` (`85.48%`)** | Active rows: `14,062` (avg **`255.57`** vs zero-diluted `37.11`) |
| **Active Vehicle Classes** | **`46 / 73`** | `27` classes recorded zero total sales across the entire period |
| **Peak / Lowest Month** | **`May 2023` / `Jun 2014`** | `158,131` units / `149` units |

*(Comparing partial January 2024 against full-year 2023 would falsely show `-90.61%`. See [`docs/academic_report.md`](docs/academic_report.md) for full methodology and interpretation caveats.)*

---

## Technology Stack

- **Data Engineering & QA:** Python, Pandas, NumPy, `unittest`, `logging`, `pathlib`, `getpass`
- **Database & SQL:** MySQL 8.0, SQLAlchemy, PyMySQL, Analytical SQL & Views
- **Business Intelligence:** Power BI Desktop, **PBIP / PBIR / TMDL**, Power Query M, DAX, Custom Dark JSON Theme, SVG Canvases, Offline TopoJSON `shapeMap`
- **Tooling & CI:** Git, GitHub, GitHub Actions (`.github/workflows/ci.yml`)

---

## Repository Structure

```text
automated-data-analytics-pipeline/
├── .github/workflows/
│   └── ci.yml                              # Python compile, unittest & reconciliation CI
├── Data/
│   ├── raw/india_ev_sales.csv              # 96,845 raw records (8 columns)
│   └── processed/india_ev_sales_cleaned.csv# 96,845 cleaned records (9 columns)
├── docs/
│   ├── academic_report.md                  # Master's academic write-up
│   ├── dashboard_guide.md                  # Opening, parameters, screenshots & map notes
│   ├── data_dictionary.md                  # CSV, Star Schema & DAX definitions
│   ├── data_quality_report.md              # Profiling checks, sparsity & gaps
│   ├── methodology.md                      # ETL, time-basis & reconciliation methods
│   ├── project_architecture.md             # Layer diagram & design decisions
│   └── validation_report.md                # Live DAX & PBIR validation summary
├── power bi/
│   ├── India_EV_Sales_Analytics.pbix       # Original baseline PBIX (untouched backup)
│   ├── India_EV_Sales_Analytics_Premium/   # Version-controlled PBIP (TMDL + PBIR)
│   ├── backgrounds/                        # 4 widescreen 1280×720 SVG canvases
│   ├── dax/measures.dax                    # Organized 34-measure DAX library
│   ├── docs/                               # Build guide, model spec, checklist & live report
│   ├── power_query/                        # Parameterized M scripts (CSV / MySQL)
│   └── theme/india_ev_dark_theme.json      # Dark navy, electric blue & teal JSON theme
├── sql/
│   ├── create_tables.sql                   # Non-destructive MySQL DDL + 2 helper views
│   └── analysis_queries.sql                # 8 analytical SQL queries
├── src/
│   ├── inspect_data.py
│   ├── profile_data.py
│   ├── clean_data.py
│   ├── load_to_mysql.py
│   ├── etl_pipeline.py
│   └── validate_metrics.py                 # Independent Python KPI reconciliation
├── tests/
│   └── test_pipeline.py                    # 11 automated dataset, SQL & PBIR tests
├── .env.example                            # Placeholder MySQL config template
├── .gitignore
├── requirements.txt
└── README.md
```

---

## Setup & Execution (Windows)

### 1. Python Environment & Automated Validation
```powershell
git clone https://github.com/12205120/automated-data-analytics-pipeline.git
cd automated-data-analytics-pipeline
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt

# Run automated integrity tests and KPI reconciliation
python -m unittest discover -s tests -v
python src/validate_metrics.py
```

### 2. MySQL Setup (Optional Relational Storage)
1. Copy `.env.example` to `.env` *(for reference; never commit real credentials)*.
2. Execute [`sql/create_tables.sql`](sql/create_tables.sql) in MySQL Workbench to create `ev_analytics.ev_sales`, primary key, checks, indexes, and read-only helper views (`vw_ev_sales_complete_years`, `vw_ev_sales_jan_yoy`).
3. Run `python src/etl_pipeline.py` (prompts securely for your MySQL password via `getpass` and loads transactionally into an empty table).
4. Run the 8 analytical queries in [`sql/analysis_queries.sql`](sql/analysis_queries.sql).

### 3. Opening the Premium Power BI Project
1. Open [`power bi/India_EV_Sales_Analytics_Premium/India_EV_Sales_Analytics_Premium.pbip`](power%20bi/India_EV_Sales_Analytics_Premium/India_EV_Sales_Analytics_Premium.pbip) in Power BI Desktop.
2. If your local folder differs from the default, update **`p_CsvFilePath`** under **Home → Transform data → Edit parameters**.
3. Click **Home → Refresh**. *(To switch to MySQL later, change `p_SourceMode` to `"MySQL"`.)*
4. On **Geographic Intelligence**, if Shape Map prompts to confirm the custom map file, select `StaticResources/RegisteredResources/india_states_topo.json`.
5. Save your local desktop copy via **File → Save As** → `power bi/India_EV_Sales_Analytics_Premium.pbix` *(original `India_EV_Sales_Analytics.pbix` stays untouched)*.

---

## Data Quality & Limitations

- **Zero missing values, zero exact duplicates, zero business-key duplicates, zero negative values** across all `96,845` rows.
- **`85.48%` zero-sales records (`82,783` rows)** — intentionally retained and distinguished from missing observations.
- **Absent Geographies:** `Telangana` and `Lakshadweep` are absent from the source dataset (`34` States/UTs present).
- **Missing Months:** `Ladakh` lacks `2020-05`; `Puducherry` lacks `2020-04`.
- **Scope:** Descriptive analysis only; no revenue, OEM, ICE baseline/penetration %, or charging-infrastructure fields exist in this dataset.
- **Not Yet Automated:** MySQL connection config in `src/etl_pipeline.py` currently uses local defaults (`127.0.0.1:3306`, `root`) + `getpass` rather than loading `.env`, and `etl_pipeline.py` halts rather than upserting if `ev_sales` already contains rows.

---

## Documentation Index

- [Project Architecture](docs/project_architecture.md) · [Data Dictionary](docs/data_dictionary.md) · [Methodology](docs/methodology.md)
- [Data Quality Report](docs/data_quality_report.md) · [Validation Report Summary](docs/validation_report.md) · [Dashboard Guide](docs/dashboard_guide.md)
- [Master's Academic Report](docs/academic_report.md) · [Live Power BI Reconciliation Log](power%20bi/docs/VALIDATION_REPORT.md)

## Author & Attribution

**Shaik Rameez** — [GitHub @12205120](https://github.com/12205120) · [LinkedIn](https://www.linkedin.com/in/rameez15)

India State/UT TopoJSON boundaries used in the offline Shape Map originate from the open-source repository `udit-001/india-maps-data` (`topojson/india.json`, extracted to 36 state/UT polygons).
