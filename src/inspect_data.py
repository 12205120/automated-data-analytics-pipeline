
import pandas as pd
from pathlib import Path

# Resolve raw dataset path relative to repository root
project_folder = Path(__file__).resolve().parent.parent
raw_file = project_folder / "Data" / "raw" / "india_ev_sales.csv"

# Read the raw dataset
df = pd.read_csv(raw_file)

# Display first five rows
print("\nFIRST FIVE ROWS:")
print(df.head())

# Display dataset dimensions
print("\nDATASET SHAPE:")
print(df.shape)

# Display column names
print("\nCOLUMN NAMES:")
print(df.columns.tolist())

# Display data types and non-null values
print("\nDATASET INFORMATION:")
df.info()

# Check missing values
print("\nMISSING VALUES:")
print(df.isnull().sum())

# Check duplicate records
print("\nDUPLICATE RECORDS:")
print(df.duplicated().sum())
