
import pandas as pd
from pathlib import Path

# 1. Load the raw dataset relative to repository root
project_folder = Path(__file__).resolve().parent.parent
raw_file = project_folder / "Data" / "raw" / "india_ev_sales.csv"
df = pd.read_csv(raw_file)

print("========== DATA QUALITY REPORT ==========")

# 2. Check date format
df["Parsed_Date"] = pd.to_datetime(
    df["Date"],
    format="%d-%m-%Y",
    errors="coerce"
)

print("\n1. INVALID DATES:")
print(df["Parsed_Date"].isna().sum())

# 3. Check whether Year matches the Date year
year_mismatch = (
    df["Year"] != df["Parsed_Date"].dt.year
)

print("\n2. YEAR AND DATE MISMATCHES:")
print(year_mismatch.sum())

# 4. Check year range
print("\n3. YEAR RANGE:")
print("Minimum year:", df["Year"].min())
print("Maximum year:", df["Year"].max())

# 5. Check unique months
print("\n4. MONTH VALUES:")
print(sorted(df["Month"].dropna().unique()))

# 6. Check unique states
print("\n5. NUMBER OF STATES:")
print(df["State"].nunique())

# 7. Check vehicle categories and types
print("\n6. VEHICLE CATEGORIES:")
print(df["Vehicle_Category"].unique())

print("\n7. VEHICLE TYPES:")
print(df["Vehicle_Type"].unique())

# 8. Check EV sales quantity
print("\n8. SALES QUANTITY SUMMARY:")
print(df["EV_Sales_Quantity"].describe())

print("\n9. NEGATIVE SALES QUANTITIES:")
print((df["EV_Sales_Quantity"] < 0).sum())

print("\n10. ZERO SALES QUANTITIES:")
print((df["EV_Sales_Quantity"] == 0).sum())

print("\n========== REPORT COMPLETED ==========")
