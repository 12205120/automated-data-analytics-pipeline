# Automated Data Analytics Pipeline – India EV Sales Analytics

## Project Overview

This project analyzes India's electric vehicle (EV) sales data from 2014 to 2024 using Python, SQL, MySQL, and Power BI.

It implements a data analytics workflow covering data inspection, profiling, cleaning, database loading, SQL analysis, and interactive dashboard development.

## Tools and Technologies

- **Python:** Data processing and automation
- **Pandas & NumPy:** Data cleaning and analysis
- **OpenPyXL:** Spreadsheet support
- **MySQL:** Data storage and SQL analysis
- **SQLAlchemy & PyMySQL:** Python–MySQL connectivity
- **Power BI:** Interactive dashboard development
- **Git & GitHub:** Version control and project hosting

## Project Structure

```text
Automated-Data-Analytics-Pipeline/
├── data/
│   ├── raw/
│   └── processed/
├── notebooks/
├── src/
│   ├── inspect_data.py
│   ├── profile_data.py
│   ├── clean_data.py
│   ├── load_to_mysql.py
│   └── etl_pipeline.py
├── sql/
│   ├── create_tables.sql
│   └── analysis_queries.sql
├── powerbi/
│   └── India_EV_Sales_Analytics.pbix
├── logs/
├── requirements.txt
└── README.md
```

## Dataset

The project uses an India EV sales dataset covering 2014–2024.

- Records: 96,845
- States and Union Territories: 34
- Years: 2014–2024
- Source columns include year, month, date, vehicle class, vehicle category, vehicle type, state, and EV sales quantity.

## Data Processing

The Python workflow includes:

1. Inspecting the source dataset.
2. Profiling columns and checking data quality.
3. Cleaning and transforming the dataset.
4. Creating a processed CSV file.
5. Loading the cleaned records into MySQL.

The cleaned dataset contains an additional `Month_Number` column to support chronological analysis.

## Database

Database: `ev_analytics`

Main table: `ev_sales`

The table contains 96,845 loaded records.

SQL analysis includes yearly trends, state-level comparisons, vehicle-category analysis, monthly trends, and other sales summaries.

## Power BI Dashboard

The interactive dashboard contains four analytical pages:

1. **EV Sales Overview** – Overall sales indicators and sales distribution.
2. **State Analysis** – State-level comparisons and category breakdowns.
3. **Vehicle Analysis** – Sales by vehicle category and vehicle type.
4. **Yearly Trends & Insights** – Yearly performance, growth comparisons, and category trends.

## Key Data Quality Findings

- 96,845 records were profiled.
- No missing values were found in the source dataset.
- No exact duplicate rows were found.
- No negative sales quantities were found.
- Zero-quantity records were retained rather than removed without justification.

## How to Run

1. Clone or download this repository.
2. Create and activate a Python virtual environment.
3. Install dependencies:

   `pip install -r requirements.txt`

4. Place the source dataset in `data/raw/`.
5. Configure your local MySQL connection settings.
6. Run the Python scripts in the `src/` folder in workflow order.
7. Execute the SQL scripts in MySQL Workbench.
8. Open the Power BI file in the `powerbi/` folder.

**Note:** Update the database connection settings for your own MySQL installation. Do not upload database passwords or other credentials.

## Project Objective

The objective is to demonstrate an end-to-end data analytics workflow, from raw data processing and relational database storage to SQL analysis and interactive business intelligence reporting.

## Author

Created as a portfolio project demonstrating Python, SQL, MySQL, data analytics, ETL, and Power BI skills.