# Data Model Specification — India EV Sales Analytics (Star Schema)

## 1. Architecture Summary

This model replaces the baseline single flat `ev_sales` table with a clean **Star Schema** in Power BI, powered by parameterized **Power Query M** scripts (`power bi/power_query/`).

- **Initial Source:** `Data/processed/india_ev_sales_cleaned.csv` (`p_SourceMode = "CSV"`)
- **Future Source:** MySQL `ev_analytics.ev_sales` (`p_SourceMode = "MySQL"`) — zero DAX or visual changes required.
- **Staging Layer:** `stg_ev_sales` *(Enable Load = OFF)* — isolates source connection and type standardization from the semantic model.
- **Auto Date/Time:** Turn **OFF** (`File → Options → Data Load → Time intelligence → Auto date/time`).

```mermaid
erDiagram
    Dim_Date ||--o{ Fact_EV_Sales : "Date (1:* Single)"
    Dim_Geography ||--o{ Fact_EV_Sales : "State_Key (1:* Single)"
    Dim_Vehicle ||--o{ Fact_EV_Sales : "Vehicle_Key (1:* Single)"

    Fact_EV_Sales {
        date Date FK
        int State_Key FK
        int Vehicle_Key FK
        int EV_Sales_Quantity
        int Is_Positive_Sale
    }
    Dim_Date {
        date Date PK
        int Year
        int Month_Number
        text Month_Short
        text Month_Name
        int Quarter_Number
        text Quarter
        text Year_Month
        int Year_Month_Sort
        logical Is_Complete_Year
        text Year_Type
        logical Has_Actual_Data
        logical Is_January
        int Fiscal_Year_Start
        text Fiscal_Year_IN
    }
    Dim_Geography {
        int State_Key PK
        text State_Raw
        text State_Display_Name
        text State_Map_Name
        text State_Or_UT
        text Region
    }
    Dim_Vehicle {
        int Vehicle_Key PK
        text Vehicle_Category
        int Category_Sort_Order
        text Vehicle_Type_Raw
        text Vehicle_Type_Display
        text Vehicle_Class_Raw
        text Vehicle_Class_Display
        logical Is_Core_Category
        logical Has_Ever_Sold
    }
```

## 2. Why Single `Dim_Vehicle` Instead of Snowflaking?

Every `Vehicle_Class` (73) maps strictly **1:1** to one `Vehicle_Type` (12) and one `Vehicle_Category` (5) — verified with **0 conflicts**. Snowflaking into three chained dimension tables adds extra relationship hops and slower filtering with zero analytical gain because there are no separate Category- or Type-grain fact tables. Keeping all three levels inside `Dim_Vehicle` enables a native **Power BI Hierarchy**:

`Vehicle Hierarchy` → `Vehicle_Category` → `Vehicle_Type_Display` → `Vehicle_Class_Display`

## 3. Relationships & Cardinality

| From (One Side) | To (Many Side) | Cardinality | Cross-Filter | Active |
| :--- | :--- | :---: | :---: | :---: |
| `Dim_Date[Date]` | `Fact_EV_Sales[Date]` | `1 : *` | Single | Yes |
| `Dim_Geography[State_Key]` | `Fact_EV_Sales[State_Key]` | `1 : *` | Single | Yes |
| `Dim_Vehicle[Vehicle_Key]` | `Fact_EV_Sales[Vehicle_Key]` | `1 : *` | Single | Yes |

## 4. Table-by-Table Configuration Rules

### `Fact_EV_Sales` (96,845 rows)
- **Grain:** `(Date, State_Key, Vehicle_Key)` — strictly unique.
- **Hide from Report View:** `Date`, `State_Key`, `Vehicle_Key`, `EV_Sales_Quantity`, `Is_Positive_Sale` *(all reporting goes through explicit `_Measures` DAX!).*

### `Dim_Date` (4,018 daily rows: `2014-01-01` – `2024-12-31`)
- **Mark as Date Table** using `Dim_Date[Date]`.
- **Sort By Columns:**
  - `Month_Short` → sort by `Month_Number`
  - `Month_Name` → sort by `Month_Number`
  - `Year_Month` → sort by `Year_Month_Sort`
- **Summarization:** Set `Year`, `Month_Number`, `Quarter_Number`, `Year_Month_Sort`, `Fiscal_Year_Start` to **Do not summarize**.
- **Partial Year Guard:** `Is_Complete_Year = TRUE` for `2014–2023`, `FALSE` for `2024` (January only). `Has_Actual_Data = TRUE` through `2024-01-31`.

### `Dim_Geography` (34 rows)
- **Data Category:**
  - `State_Display_Name` → `State or Province`
  - `State_Map_Name` → `State or Province` *(formatted with `", India"` and expanded UT names for reliable Bing/Azure Maps geocoding)*
- **Hide:** `State_Key`, `State_Raw`.
- **Known Source Gaps:** `Telangana` and `Lakshadweep` are absent from the source dataset; `Ladakh` lacks `2020-05`; `Puducherry` lacks `2020-04`.

### `Dim_Vehicle` (73 rows)
- **Sort By Column:** `Vehicle_Category` → sort by `Category_Sort_Order` (`2-Wheelers`, `3-Wheelers`, `4-Wheelers`, `Bus`, `Others`).
- **Hide:** `Vehicle_Key`, `Category_Sort_Order`, `Vehicle_Type_Raw`, `Vehicle_Class_Raw`.
- **Helper Flags:**
  - `Is_Core_Category = FALSE` for `Others` (54,423 rows / 56.20% of table, only 0.24% of sales).
  - `Has_Ever_Sold = FALSE` for the 27 zero-sales-only classes (10,336 rows, including `INSTITUTION BUS`).

### `_Measures`
- Create via **Home → Enter Data** (single blank column renamed later & hidden after adding first measure).
- Organize every measure from `power bi/dax/measures.dax` into its documented Display Folder (`01 Core Sales` through `05 Dynamic UI & Formatting Helpers`).

## 5. Switching to MySQL in the Future

1. Ensure MySQL `ev_analytics.ev_sales` is populated using `sql/create_tables.sql` and `src/etl_pipeline.py`.
2. In Power BI Desktop: **Home → Transform data → Edit parameters**.
3. Change `p_SourceMode` from `"CSV"` to `"MySQL"`.
4. Confirm `p_MySqlServer` (`127.0.0.1:3306`) and `p_MySqlDatabase` (`ev_analytics`).
5. Click **Close & Apply** and enter MySQL credentials when prompted. All tables, relationships, DAX, and visuals refresh without modification.
