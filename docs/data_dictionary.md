# Data Dictionary

## 1. Source & Cleaned CSV Schema

- **Raw File:** `Data/raw/india_ev_sales.csv` (`96,845` rows × `8` columns)
- **Cleaned File:** `Data/processed/india_ev_sales_cleaned.csv` (`96,845` rows × `9` columns)
- **Natural Grain:** `(Date, State, Vehicle_Class)` — verified unique across all `96,845` records.

| Column | Raw Type | Cleaned Type | Distinct | Description |
| :--- | :--- | :--- | :---: | :--- |
| `Year` | `int64` | `int64` | 11 | Calendar year (`2014`–`2024`). **2024 contains January only.** |
| `Month` | `str` | `str` | 12 | Lowercase 3-letter month abbreviation (`jan`–`dec`). |
| `Date` | `str` (`DD-MM-YYYY`) | `str` (`YYYY-MM-DD`) | 121 | Month-start date (`day = 1` for every record), spanning `2014-01-01` to `2024-01-01`. |
| `Vehicle_Class` | `str` | `str` | 73 | Lowest-level vehicle classification (strictly maps many-to-one to `Vehicle_Type` and `Vehicle_Category`). |
| `Vehicle_Category` | `str` | `str` | 5 | High-level category: `2-Wheelers`, `3-Wheelers`, `4-Wheelers`, `Bus`, `Others`. |
| `Vehicle_Type` | `str` | `str` | 12 | Mid-level usage/speed segment (e.g., `2W_PERSONAL`, `3W_SHARED_LOWSPEED`, `4W_PERSONAL`, `BUS`, `INSTITUTION BUS`, `OTHERS`). |
| `State` | `str` | `str` | 34 | Indian State or Union Territory (`Telangana` and `Lakshadweep` absent from source). |
| `EV_Sales_Quantity` | `int64` | `int64` | — | Non-negative count of recorded EV sales (`0` to `20,584`; `82,783` zeros). |
| `Month_Number` | *(absent)* | `int64` | 12 | Derived integer `1`–`12` mapped from `Month`; matches `MONTH(Date)` on 100% of rows. |

## 2. Power BI Star Schema Tables

### `Fact_EV_Sales` (96,845 rows)
| Column | Type | Key / Role | Notes |
| :--- | :--- | :--- | :--- |
| `Date` | `dateTime` | FK → `Dim_Date[Date]` | Hidden in Report View |
| `State_Key` | `int64` | FK → `Dim_Geography[State_Key]` | Hidden in Report View |
| `Vehicle_Key` | `int64` | FK → `Dim_Vehicle[Vehicle_Key]` | Hidden; joined via 3-column composite key |
| `EV_Sales_Quantity` | `int64` | Measure base | Hidden; aggregated via `_Measures` |
| `Is_Positive_Sale` | `int64` | Indicator (`0`/`1`) | Hidden; `1` when `EV_Sales_Quantity > 0` |

### `Dim_Date` (4,018 daily rows: `2014-01-01` – `2024-12-31`)
Marked as Date Table on `Date`. Key attributes: `Year`, `Month_Number`, `Month_Short` (sorted by `Month_Number`), `Month_Name` (sorted by `Month_Number`), `Quarter_Number`, `Quarter`, `Year_Month` (sorted by `Year_Month_Sort`), `Is_Complete_Year` (`TRUE` for `2014–2023`, `FALSE` for `2024`), `Year_Type`, `Has_Actual_Data` (`TRUE` through `2024-01-31`), `Is_January`, `Fiscal_Year_Start`, `Fiscal_Year_IN` (Apr–Mar Indian fiscal year).

### `Dim_Geography` (34 rows)
`State_Key` (PK, hidden), `State_Raw` (hidden), `State_Display_Name` (`DNH and DD` → `Dadra & Nagar Haveli and Daman & Diu`; `Andaman & Nicobar Island` → `Andaman & Nicobar Islands`), `State_Map_Name` (exact match to TopoJSON `properties.st_nm`), `State_Or_UT`, `Region`.

### `Dim_Vehicle` (73 rows)
`Vehicle_Key` (PK, hidden), `Vehicle_Category` (sorted by `Category_Sort_Order`), `Vehicle_Type_Raw` (hidden), `Vehicle_Type_Display`, `Vehicle_Class_Raw` (hidden), `Vehicle_Class_Display` (normalized casing/parentheses, `"snorked ladders"` → `"Snorkel Ladders"`), `Is_Core_Category` (`Vehicle_Category <> "Others"`), `Has_Ever_Sold` (`46` `TRUE`, `27` `FALSE`), plus `Vehicle Hierarchy` (`Category → Type → Class`).

## 3. Core DAX Measures (`_Measures`, 34 measures)

| Measure | Folder | Formula Summary | Verified Overall Value |
| :--- | :--- | :--- | :---: |
| `Total EV Sales` | `01 Core Sales` | `SUM(Fact_EV_Sales[EV_Sales_Quantity])` | `3,593,811` |
| `Annual EV Sales` | `01 Core Sales` | `Total EV Sales` where `Is_Complete_Year = TRUE` | `3,450,629` |
| `Monthly EV Sales` | `01 Core Sales` | `Total EV Sales` where `Has_Actual_Data = TRUE` | `3,593,811` |
| `Avg Sales per Active Record` | `01 Core Sales` | `AVERAGE` where `Is_Positive_Sale = 1` | `255.6` |
| `Total Records` | `02 Activity & Coverage` | `COUNTROWS(Fact_EV_Sales)` | `96,845` |
| `Active Sales Records` | `02 Activity & Coverage` | `COUNTROWS` where `Is_Positive_Sale = 1` | `14,062` |
| `Zero Sales %` | `02 Activity & Coverage` | `DIVIDE([Zero Sales Records], [Total Records])` | `85.5%` |
| `Active Vehicle Classes` | `02 Activity & Coverage` | Distinct `Vehicle_Key` with positive sales | `46` *(of 73)* |
| `Total States Covered` | `02 Activity & Coverage` | Distinct `State_Key` in `Fact_EV_Sales` | `34` |
| `Jan 2023 EV Sales` | `03 Time & Growth` | `Total EV Sales` for `Year=2023, Month=1` | `102,839` |
| `Jan 2024 EV Sales` | `03 Time & Growth` | `Total EV Sales` for `Year=2024, Month=1` | `143,182` |
| `January YoY Growth` | `03 Time & Growth` | `Jan 2024 - Jan 2023` | `+40,343` |
| `January YoY Growth %` | `03 Time & Growth` | `DIVIDE([January YoY Growth], [Jan 2023 EV Sales])` | `+39.2%` (`+39.23%`) |
| `Full-Year YoY Growth %` | `03 Time & Growth` | Complete years `2015–2023` only (`BLANK` on 2014 & 2024) | Year-scoped |
| `CAGR 2014-2023` | `03 Time & Growth` | `(Sales_2023 / Sales_2014)^(1/9) - 1` | `+104.9%` (`+104.94%`) |
| `Sales Contribution Percentage` | `04 Share & Ranking` | Share vs `ALLSELECTED(Fact_EV_Sales)` | Context-scoped |
| `State Rank` | `04 Share & Ranking` | Dense `RANKX` across `ALLSELECTED(Dim_Geography)` | `1`–`34` |
| `Top 5 States Share %` | `04 Share & Ranking` | Sum of top 5 states / total selected states | `54.2%` (`54.15%`) |
