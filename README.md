# Automated Data Analytics Pipeline — India EV Sales (2014–2024)

<p>
  <img src="https://img.shields.io/badge/Python-0B1221?style=flat-square&logo=python&logoColor=22D3EE" alt="Python" />
  <img src="https://img.shields.io/badge/Pandas-0B1221?style=flat-square&logo=pandas&logoColor=38BDF8" alt="Pandas" />
  <img src="https://img.shields.io/badge/NumPy-0B1221?style=flat-square&logo=numpy&logoColor=3B82F6" alt="NumPy" />
  <img src="https://img.shields.io/badge/MySQL-0B1221?style=flat-square&logo=mysql&logoColor=22D3EE" alt="MySQL" />
  <img src="https://img.shields.io/badge/SQLAlchemy-0B1221?style=flat-square&logo=sqlalchemy&logoColor=8B5CF6" alt="SQLAlchemy" />
  <img src="https://img.shields.io/badge/Power%20BI-0B1221?style=flat-square&logo=chartdotjs&logoColor=FACC15" alt="Power BI" />
</p>

## Project Overview

An end-to-end data analytics and ETL pipeline analysing **India's electric vehicle (EV) sales from 2014 to 2024**. The workflow extracts raw CSV records, validates and transforms them with Python and Pandas, loads the cleaned dataset into **MySQL** via SQLAlchemy/PyMySQL, executes **8 analytical SQL queries**, and presents insights in a **4-page Power BI dashboard**.

## Problem Statement

Raw multi-year EV registration and sales datasets require consistent typing, date parsing, month standardisation, and integrity validation before they can reliably power SQL aggregations or executive dashboards. This project structures that workflow into a repeatable, logged ETL pipeline.

## Key Features

- **Automated ETL Script (`src/etl_pipeline.py`)**: Extracts raw data, checks required schema columns, normalises text and month names, maps `Month_Number`, validates types/nulls/non-negative quantities/year-date consistency, writes cleaned CSV output, logs execution to `logs/pipeline.log`, and loads records into MySQL with duplicate-load protection.
- **Modular Utility Scripts**: Standalone scripts for inspection (`inspect_data.py`), profiling (`profile_data.py`), cleaning (`clean_data.py`), and database loading (`load_to_mysql.py`).
- **SQL Analytics (`sql/analysis_queries.sql`)**: 8 queries covering overall KPIs, year-wise growth, month-wise trends, state rankings, vehicle category/type breakdowns, year-by-category trends, and zero- vs. positive-sales record counts.
- **Interactive Power BI Report**: Four pages — *EV Sales Overview*, *State Analysis*, *Vehicle Analysis*, and *Yearly Trends & Insights*.
- **Secure Credential Prompt**: Uses `getpass` for MySQL password input rather than hardcoding credentials in source code.

## Dataset Overview

| Attribute | Details |
| :--- | :--- |
| Total records | 96,845 |
| Time period | 2014–2024 |
| Geography | 34 States and Union Territories |
| Key columns | `Year`, `Month`, `Date`, `Vehicle_Class`, `Vehicle_Category`, `Vehicle_Type`, `State`, `EV_Sales_Quantity` |
| Data quality checks | Zero missing values, zero exact duplicates, no negative quantities; zero-quantity records retained |

## Tech Stack

- **Language**: Python
- **Data Processing**: Pandas, NumPy, OpenPyXL
- **Database & ORM**: MySQL, SQL, SQLAlchemy, PyMySQL
- **Visualisation**: Power BI, Matplotlib
- **Tooling**: Git, GitHub, Python `logging`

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

## Usage

1. Ensure MySQL is running locally on `127.0.0.1:3306` with an `ev_analytics` database and an `ev_sales` table matching the cleaned CSV schema.
2. Run the automated end-to-end pipeline:
   ```bash
   python src/etl_pipeline.py
   ```
   Or run individual stages:
   ```bash
   python src/inspect_data.py
   python src/profile_data.py
   python src/clean_data.py
   python src/load_to_mysql.py
   ```
3. Enter your MySQL root password when prompted securely via `getpass`.
4. Open and execute `sql/analysis_queries.sql` in MySQL Workbench.
5. Open `power bi/India_EV_Sales_Analytics.pbix` in Power BI Desktop to explore the four dashboard pages.

## Pipeline Outputs

- Cleaned dataset saved to `Data/processed/india_ev_sales_cleaned.csv` (96,845 records).
- Verified record count loaded into `ev_analytics.ev_sales` with row-count validation inside a transaction (`chunksize=1000`, `method="multi"`).
- Execution audit trail recorded in `logs/pipeline.log` at runtime.

> *Note: Dashboard screenshots are not yet committed to this repository; open the `.pbix` file in Power BI Desktop to view the visuals.*

## Limitations & Future Improvements

- **Case-Sensitive Path Mismatch**: Python scripts reference lowercase `data/` while the committed folder is named `Data/`. On Windows this works automatically, but Linux/macOS users should align the casing.
- **Empty DDL Script**: `sql/create_tables.sql` is currently empty — adding the explicit `CREATE TABLE ev_sales (...)` statement and indexes will make setup fully self-contained.
- **Hardcoded DB Config**: Host, port, database, and username (`root`) are defined directly in code; moving them to environment variables (`.env`) will improve portability and security.
- **Dashboard Previews & Tests**: Export PNG screenshots of the four Power BI pages and add `pytest` unit tests for `transform_data()`.
- **Controlled Refresh**: Extend the loader to support idempotent upsert/replace strategies rather than halting when rows already exist.

## Author

**Shaik Rameez** — [GitHub @12205120](https://github.com/12205120)
