"""Read-only reconciliation script for India EV Sales Analytics Power BI DAX measures.

Reads Data/processed/india_ev_sales_cleaned.csv and prints exact expected values
for every KPI, category, state, annual trend (2014-2023 complete years), and
like-for-like January YoY comparison (Jan 2024 vs Jan 2023).
"""

from pathlib import Path
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent.parent
CLEANED_CSV = BASE_DIR / "Data" / "processed" / "india_ev_sales_cleaned.csv"


def main() -> None:
    df = pd.read_csv(CLEANED_CSV, parse_dates=["Date"])
    total_sales = int(df["EV_Sales_Quantity"].sum())
    total_records = int(len(df))
    active_df = df[df["EV_Sales_Quantity"] > 0]
    active_records = int(len(active_df))
    zero_records = total_records - active_records
    active_classes = int(active_df["Vehicle_Class"].nunique())
    total_classes = int(df["Vehicle_Class"].nunique())
    total_states = int(df["State"].nunique())
    months_covered = int(df["Date"].nunique())

    complete_df = df[df["Year"].between(2014, 2023)]
    complete_sales = int(complete_df["EV_Sales_Quantity"].sum())

    jan_2023_sales = int(df[(df["Year"] == 2023) & (df["Month_Number"] == 1)]["EV_Sales_Quantity"].sum())
    jan_2024_sales = int(df[(df["Year"] == 2024) & (df["Month_Number"] == 1)]["EV_Sales_Quantity"].sum())
    jan_yoy_diff = jan_2024_sales - jan_2023_sales
    jan_yoy_pct = (jan_yoy_diff / jan_2023_sales) * 100 if jan_2023_sales else float("nan")

    sales_2014 = int(df[df["Year"] == 2014]["EV_Sales_Quantity"].sum())
    sales_2023 = int(df[df["Year"] == 2023]["EV_Sales_Quantity"].sum())
    cagr_14_23 = ((sales_2023 / sales_2014) ** (1 / 9) - 1) * 100

    print("=== 1. OVERALL KPI RECONCILIATION ===")
    print(f"Total EV Sales               : {total_sales:,}")
    print(f"Annual EV Sales (2014-2023)  : {complete_sales:,}")
    print(f"Jan 2024 EV Sales (partial)  : {jan_2024_sales:,}")
    print(f"Total Records                : {total_records:,}")
    print(f"Active Sales Records (>0)    : {active_records:,} ({active_records / total_records * 100:.2f}%)")
    print(f"Zero Sales Records (=0)      : {zero_records:,} ({zero_records / total_records * 100:.2f}%)")
    print(f"Active Vehicle Classes       : {active_classes} / {total_classes}")
    print(f"Total States/UTs Covered     : {total_states}")
    print(f"Distinct Months Covered      : {months_covered}")
    print(f"Avg Sales per Active Record  : {active_df['EV_Sales_Quantity'].mean():.2f}")
    print(f"Peak Single-Record Sales     : {int(df['EV_Sales_Quantity'].max()):,}")
    print(f"CAGR (2014-2023, 9 periods)  : {cagr_14_23:.2f}%")
    print(f"Jan 2023 EV Sales            : {jan_2023_sales:,}")
    print(f"Jan 2024 EV Sales            : {jan_2024_sales:,}")
    print(f"January YoY Growth (Units)   : {jan_yoy_diff:+,}")
    print(f"January YoY Growth (%)       : {jan_yoy_pct:+.2f}%")

    print("\n=== 2. ANNUAL EV SALES (COMPLETE YEARS 2014-2023 ONLY) ===")
    yr = complete_df.groupby("Year")["EV_Sales_Quantity"].sum().rename("sales").to_frame()
    yr["yoy_diff"] = yr["sales"].diff()
    yr["yoy_pct"] = yr["sales"].pct_change() * 100
    yr["share_of_full_yrs_pct"] = yr["sales"] / complete_sales * 100
    print(yr.to_string(formatters={
        "sales": "{:,.0f}".format,
        "yoy_diff": lambda x: "-" if pd.isna(x) else f"{x:+,.0f}",
        "yoy_pct": lambda x: "-" if pd.isna(x) else f"{x:+.2f}%",
        "share_of_full_yrs_pct": "{:.2f}%".format,
    }))

    print("\n=== 3. MONTHLY EV SALES BENCHMARKS ===")
    mo = df.groupby("Date")["EV_Sales_Quantity"].sum()
    print(f"Average Monthly EV Sales     : {mo.mean():,.2f}")
    print(f"Peak Month                   : {mo.idxmax().strftime('%Y-%m')} -> {int(mo.max()):,}")
    print(f"Lowest Month                 : {mo.idxmin().strftime('%Y-%m')} -> {int(mo.min()):,}")
    print(f"2023 Avg Monthly Sales       : {df[df['Year'] == 2023].groupby('Date')['EV_Sales_Quantity'].sum().mean():,.2f}")

    print("\n=== 4. SALES BY VEHICLE CATEGORY & CONTRIBUTION % ===")
    cat = df.groupby("Vehicle_Category").agg(
        total_sales=("EV_Sales_Quantity", "sum"),
        records=("EV_Sales_Quantity", "size"),
        active_records=("EV_Sales_Quantity", lambda s: (s > 0).sum()),
        active_classes=("Vehicle_Class", lambda s: s[df.loc[s.index, "EV_Sales_Quantity"] > 0].nunique()),
    ).sort_values("total_sales", ascending=False)
    cat["share_pct"] = cat["total_sales"] / total_sales * 100
    cat["jan_2023"] = df[(df["Year"] == 2023) & (df["Month_Number"] == 1)].groupby("Vehicle_Category")["EV_Sales_Quantity"].sum()
    cat["jan_2024"] = df[(df["Year"] == 2024) & (df["Month_Number"] == 1)].groupby("Vehicle_Category")["EV_Sales_Quantity"].sum()
    cat["jan_yoy_pct"] = (cat["jan_2024"] - cat["jan_2023"]) / cat["jan_2023"] * 100
    print(cat.to_string(formatters={
        "total_sales": "{:,.0f}".format,
        "records": "{:,.0f}".format,
        "active_records": "{:,.0f}".format,
        "share_pct": "{:.2f}%".format,
        "jan_2023": "{:,.0f}".format,
        "jan_2024": "{:,.0f}".format,
        "jan_yoy_pct": "{:+.2f}%".format,
    }))

    print("\n=== 5. TOP 10 STATES & SHARE % ===")
    st = df.groupby("State")["EV_Sales_Quantity"].sum().sort_values(ascending=False).rename("total_sales").to_frame()
    st["share_pct"] = st["total_sales"] / total_sales * 100
    st["jan_2023"] = df[(df["Year"] == 2023) & (df["Month_Number"] == 1)].groupby("State")["EV_Sales_Quantity"].sum().fillna(0)
    st["jan_2024"] = df[(df["Year"] == 2024) & (df["Month_Number"] == 1)].groupby("State")["EV_Sales_Quantity"].sum().fillna(0)
    st["jan_yoy_pct"] = ((st["jan_2024"] - st["jan_2023"]) / st["jan_2023"].replace(0, pd.NA)) * 100
    print(st.head(10).to_string(formatters={
        "total_sales": "{:,.0f}".format,
        "share_pct": "{:.2f}%".format,
        "jan_2023": "{:,.0f}".format,
        "jan_2024": "{:,.0f}".format,
        "jan_yoy_pct": lambda x: "N/A" if pd.isna(x) else f"{x:+.2f}%",
    }))
    print(f"Top 5 States Combined Sales  : {int(st.head(5)['total_sales'].sum()):,} ({st.head(5)['share_pct'].sum():.2f}%)")
    print(f"Top 10 States Combined Sales : {int(st.head(10)['total_sales'].sum()):,} ({st.head(10)['share_pct'].sum():.2f}%)")
    print(f"States with >100,000 sales   : {int((st['total_sales'] > 100_000).sum())}")

    print("\n=== 6. TOP 10 VEHICLE TYPES & SHARE % ===")
    vt = df.groupby(["Vehicle_Category", "Vehicle_Type"])["EV_Sales_Quantity"].sum().sort_values(ascending=False).rename("total_sales").to_frame()
    vt["share_pct"] = vt["total_sales"] / total_sales * 100
    print(vt.to_string(formatters={
        "total_sales": "{:,.0f}".format,
        "share_pct": "{:.2f}%".format,
    }))

    print("\n=== 7. TOP 10 VEHICLE CLASSES & SHARE % ===")
    vc = df.groupby(["Vehicle_Category", "Vehicle_Class"])["EV_Sales_Quantity"].sum().sort_values(ascending=False).rename("total_sales").to_frame()
    vc["share_pct"] = vc["total_sales"] / total_sales * 100
    print(vc.head(10).to_string(formatters={
        "total_sales": "{:,.0f}".format,
        "share_pct": "{:.2f}%".format,
    }))


if __name__ == "__main__":
    main()
