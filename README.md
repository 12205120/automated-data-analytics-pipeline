# Automated Data Analytics Pipeline — India EV Sales (2014–2024)

<p>
  <img src="https://img.shields.io/badge/Python-0D1629?style=flat-square&logo=python&logoColor=38BDF8" alt="Python" />
  <img src="https://img.shields.io/badge/MySQL-0D1629?style=flat-square&logo=mysql&logoColor=3B82F6" alt="MySQL" />
  <img src="https://img.shields.io/badge/Power%20BI-0D1629?style=flat-square&logo=chartdotjs&logoColor=FACC15" alt="Power BI" />
</p>

## Project Overview

An end-to-end **data analytics and ETL pipeline** analysing **India's electric vehicle (EV) sales from 2014 to 2024**. The pipeline extracts raw CSV records, runs profiling and validation checks with Python and Pandas, loads the cleaned dataset transactionally into **MySQL** via SQLAlchemy/PyMySQL, executes **8 analytical SQL queries**, and feeds a **4-page Power BI dashboard**.

## Problem Statement

Raw multi-year EV sales records require consistent typing, date parsing, month standardisation, and integrity validation before they can reliably power SQL reporting or executive dashboards. This project consolidates those stages into a repeatable, logged workflow.

## Architecture & Pipeline Workflow

```mermaid
flowchart LR
    A[Raw CSV<br/>india_ev_sales.csv<br/>96,845 rows] --> B[Inspect & Profile<br/>inspect_data.py<br/>profile_data.py]
    B --> C[Transform & Validate<br/>etl_pipeline.py / clean_data.py<br/>types, dates, checks]
    C --> D[Processed CSV<br/>india_ev_sales_cleaned.csv]
    C --> E[(MySQL<br/>ev_analytics.ev_sales<br/>chunked transaction)]
    C --> L[Audit Log<br/>logs/pipeline.log]
    E --> F[SQL Analytics<br/>8 queries in<br/>analysis_queries.sql]
    F --> G[Power BI Dashboard<br/>4 analytical pages]
```

## Module Breakdown (Verified from Source Code)

| Script / File | Purpose |
| :--- | :--- |
| `src/inspect_data.py` | Displays first 5 rows, dataset shape, column names, `df.info()`, missing values, and exact duplicate count. |
| `src/profile_data.py` | Runs **10 data quality checks**: invalid dates (`%d-%m-%Y`), year-vs-date mismatches, year range, unique months, state count, vehicle categories/types, sales summary stats, negative sales count, and zero sales count. |
| `src/clean_data.py` | Trims column/text whitespace, converts numeric & datetime types, standardises month names to `Month_Number`, and writes the cleaned CSV. |
| `src/load_to_mysql.py` | Prompts securely for the MySQL root password (`getpass`), verifies DB connectivity, blocks duplicate loads if `ev_sales` is non-empty, and loads records into MySQL. |
| `src/etl_pipeline.py` | Consolidated end-to-end runner combining extract, schema check, transform, validation (nulls, negative values, year-date consistency), sorting, CSV export, `logs/pipeline.log` logging, and transactional MySQL loading (`chunksize=1000`, `method="multi"`) with post-load row-count verification. |
| `sql/analysis_queries.sql` | 8 analytical queries: overall KPI summary, year-wise sales, month-wise trend, state ranking, vehicle category totals, vehicle type totals, year-by-category trends, and zero- vs. positive-sales record counts. |
| `power bi/India_EV_Sales_Analytics.pbix` | 4-page dashboard: *EV Sales Overview*, *State Analysis*, *Vehicle Analysis*, and *Yearly Trends & Insights*. |

## Dataset Summary

| Attribute | Details |
| :--- | :--- |
| Total records | 96,845 |
| Analysis period | 2014–2024 |
| Geography | 34 States and Union Territories |
| Columns | `Year`, `Month`, `Date`, `Vehicle_Class`, `Vehicle_Category`, `Vehicle_Type`, `State`, `EV_Sales_Quantity` (+ derived `Month_Number`) |
| Documented data quality | Zero missing values, zero exact duplicates, no negative quantities; zero-quantity records retained |

## Technologies Used

- **Language:** Python
- **Data Processing:** Pandas, NumPy, OpenPyXL
- **Database & ORM:** MySQL, SQL, SQLAlchemy, PyMySQL
- **Visualisation:** Power BI, Matplotlib
- **Engineering & Tooling:** Git, GitHub, Python `logging`, `getpass`, `pathlib`

## Project Structure

```text
automated-data-analytics-pipeline/
├── Data/
│   ├── raw/
│   │   └── india_ev_sales.csv
│   └── processed/
│       └── india_ev_sales_cleaned.csv
├── power bi/
│   └── India_EV_Sales_Analytics.pbix
├── sql/
│   ├── analysis_queries.sql
│   └── create_tables.sql
├── src/
│   ├── inspect_data.py
│   ├── profile_data.py
│   ├── clean_data.py
│   ├── load_to_mysql.py
│   └── etl_pipeline.py
├── requirements.txt
└── README.md
```

## Installation

1. Clone the repository:
   ```bash
   git clone https://github.com/12205120/automated-data-analytics-pipeline.git
   cd automated-data-analytics-pipeline
   ```
2. Create and activate a virtual environment:
   ```bash
   python -m venv .venv
   # Windows (PowerShell)
   .venv\Scripts\Activate.ps1
   # macOS / Linux
   source .venv/bin/activate
   ```
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Execution

1. Ensure MySQL is running locally (`127.0.0.1:3306`) with database `ev_analytics` and an empty `ev_sales` table matching the cleaned CSV schema.
2. Run the full automated ETL pipeline:
   ```bash
   python src/etl_pipeline.py
   ```
   Or execute individual stages from the repository root:
   ```bash
   python src/inspect_data.py
   python src/profile_data.py
   python src/clean_data.py
   python src/load_to_mysql.py
   ```
3. Enter your MySQL root password when prompted securely via `getpass`.
4. Run `sql/analysis_queries.sql` in MySQL Workbench.
5. Open `power bi/India_EV_Sales_Analytics.pbix` in Power BI Desktop to explore the dashboard pages.

> *No dashboard screenshots are currently committed in this repository; open the `.pbix` file in Power BI Desktop to inspect the visuals.*

## Limitations & Future Improvements

- **Path Casing (Linux/macOS):** Scripts reference lowercase `data/` while the committed folder is named `Data/`. Aligning folder/script casing ensures cross-platform portability.
- **Relative Working Directory:** `inspect_data.py` and `profile_data.py` read `"data/raw/india_ev_sales.csv"` relative to the current working directory (unlike `etl_pipeline.py`, which resolves paths via `Path(__file__)`).
- **Empty DDL File:** `sql/create_tables.sql` is currently empty (0 bytes) — adding the explicit `CREATE TABLE ev_sales (...)` definition and indexes will make setup reproducible from scratch.
- **Environment Configuration:** Move MySQL host, port, database, and username (`root`) into environment variables (`.env`) instead of constants in Python.
- **Testing & Previews:** Add `pytest` unit tests for `transform_data()` and commit exported PNG previews of the four Power BI dashboard pages.
- **Idempotent Refresh:** Support controlled upsert/replace reloads instead of halting whenever `ev_sales` already contains rows.

## Author

**Shaik Rameez** — [GitHub @12205120](https://github.com/12205120) · [LinkedIn](https://www.linkedin.com/in/rameez15)
