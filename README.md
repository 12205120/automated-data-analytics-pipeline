# Automated Data Analytics Pipeline – India EV Sales Analytics

## Project Overview

An end-to-end data analytics project analyzing India's electric vehicle (EV) sales from 2014 to 2024 using Python, SQL, MySQL, and Power BI.

The project covers data inspection, profiling, cleaning, transformation, database loading, SQL analysis, and interactive dashboard reporting.

## Technologies Used

- Python
- Pandas and NumPy
- MySQL and SQL
- SQLAlchemy and PyMySQL
- Power BI
- Git and GitHub

## Project Structure

```text
Automated-Data-Analytics-Pipeline/
├── Data/
├── src/
├── sql/
├── power bi/
├── requirements.txt
└── README.md
```

## Dataset Overview

- Total records: 96,845
- Analysis period: 2014–2024
- States and Union Territories: 34
- Data includes vehicle category, vehicle type, state, date, and EV sales quantity.

## Data Processing Workflow

1. Data inspection using Python.
2. Data profiling and quality checks.
3. Data cleaning and transformation.
4. Loading cleaned data into MySQL.
5. SQL-based analysis.
6. Interactive dashboard development using Power BI.

## Power BI Dashboard

The dashboard contains four analytical pages:

1. EV Sales Overview
2. State Analysis
3. Vehicle Analysis
4. Yearly Trends & Insights

## Data Quality

- No missing values in the original dataset.
- No exact duplicate records.
- No negative sales quantities.
- Zero-quantity records retained during cleaning.

## How to Run

1. Clone the repository.
2. Create a Python virtual environment.
3. Install dependencies:

```bash
pip install -r requirements.txt
```

4. Configure your MySQL connection.
5. Run the Python scripts in the `src/` folder.
6. Execute SQL scripts in MySQL Workbench.
7. Open the Power BI dashboard from the `power bi/` folder.

## Project Objective

To demonstrate an end-to-end data analytics workflow using Python, SQL, MySQL, ETL processes, and Power BI.

## Author

Developed as a data analytics portfolio project.
