
import pandas as pd
from pathlib import Path

# -----------------------------------
# 1. DEFINE FILE PATHS
# -----------------------------------

project_folder = Path(__file__).resolve().parent.parent

raw_file = project_folder / "data" / "raw" / "india_ev_sales.csv"

processed_folder = project_folder / "data" / "processed"
processed_folder.mkdir(parents=True, exist_ok=True)

output_file = processed_folder / "india_ev_sales_cleaned.csv"


# -----------------------------------
# 2. EXTRACT: LOAD RAW DATA
# -----------------------------------

print("Starting data cleaning process...")

df = pd.read_csv(raw_file)

print("Raw dataset loaded successfully.")
print("Original shape:", df.shape)


# -----------------------------------
# 3. CLEAN COLUMN NAMES
# -----------------------------------

df.columns = df.columns.str.strip()


# -----------------------------------
# 4. CLEAN TEXT COLUMNS
# -----------------------------------

text_columns = [
    "Month",
    "Vehicle_Class",
    "Vehicle_Category",
    "Vehicle_Type",
    "State"
]

for column in text_columns:
    df[column] = df[column].astype("string").str.strip()


# -----------------------------------
# 5. CONVERT DATA TYPES
# -----------------------------------

df["Year"] = pd.to_numeric(df["Year"], errors="raise").astype("int64")

df["EV_Sales_Quantity"] = pd.to_numeric(
    df["EV_Sales_Quantity"],
    errors="raise"
).astype("int64")

df["Date"] = pd.to_datetime(
    df["Date"],
    format="%d-%m-%Y",
    errors="raise"
)


# -----------------------------------
# 6. STANDARDIZE MONTH VALUES
# -----------------------------------

df["Month"] = df["Month"].str.lower()

month_mapping = {
    "jan": 1,
    "feb": 2,
    "mar": 3,
    "apr": 4,
    "may": 5,
    "jun": 6,
    "jul": 7,
    "aug": 8,
    "sep": 9,
    "oct": 10,
    "nov": 11,
    "dec": 12
}

df["Month_Number"] = df["Month"].map(month_mapping)

if df["Month_Number"].isna().any():
    raise ValueError("Unexpected month values found!")


# -----------------------------------
# 7. VALIDATE DATA
# -----------------------------------

if df["Date"].isna().any():
    raise ValueError("Invalid dates found!")

if (df["EV_Sales_Quantity"] < 0).any():
    raise ValueError("Negative sales quantities found!")

if (df["Year"] != df["Date"].dt.year).any():
    raise ValueError("Year and Date mismatch found!")


# -----------------------------------
# 8. CHECK DUPLICATES
# -----------------------------------

print("\nExact duplicate rows:", df.duplicated().sum())

# Do not remove zero-sales records.
# Do not aggregate or remove business-key duplicates
# until we understand the dataset's intended granularity.


# -----------------------------------
# 9. SORT DATA
# -----------------------------------

df = df.sort_values(
    by=["Year", "Month_Number", "State", "Vehicle_Category"]
)


# -----------------------------------
# 10. LOAD: SAVE CLEANED DATA
# -----------------------------------

df.to_csv(output_file, index=False)

print("\nCLEANING COMPLETED SUCCESSFULLY!")
print("Cleaned dataset shape:", df.shape)
print("Saved file:", output_file)

print("\nFinal column names:")
print(df.columns.tolist())
