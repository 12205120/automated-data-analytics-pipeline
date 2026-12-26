# Power BI Desktop Build Guide — India EV Sales Analytics (Premium Dark Edition)

> [!IMPORTANT]
> Build the report safely inside **Power BI Desktop** and save directly to **`power bi/India_EV_Sales_Analytics_Premium.pbix`**. Keep **`power bi/India_EV_Sales_Analytics.pbix`** completely untouched as your original backup. *(Tip: Starting from a blank `.pbix` and saving as `India_EV_Sales_Analytics_Premium.pbix` avoids carrying forward the 3.19 MB built-in `Bloom` theme and flat-model residue.)*

---

## Step 1 — Initial Settings & Theme Import

1. Open Power BI Desktop → **File → Options and settings → Options**.
2. Under **Current File → Data Load**: uncheck **Auto date/time**.
3. Under **Current File → Preview features**: ensure **New card visual** is enabled (default in modern builds).
4. **View → Themes → Browse for themes** → select:
   `power bi/theme/india_ev_dark_theme.json`

## Step 2 — Load Parameters & Star Schema (Power Query)

Open **Home → Transform data**:

1. **Manage Parameters → New Parameter** — create all 4 parameters exactly as defined in `power bi/power_query/parameters.pq`:
   - `p_SourceMode` (Text, List: `CSV`, `MySQL`, Current: `CSV`)
   - `p_CsvFilePath` (Text: `C:\Dell\Automated-Data-Analytics-Pipeline\Data\processed\india_ev_sales_cleaned.csv`)
   - `p_MySqlServer` (Text: `127.0.0.1:3306`)
   - `p_MySqlDatabase` (Text: `ev_analytics`)
2. Create **Blank Queries** in this order, paste each `.pq` script via **Advanced Editor**, and rename exactly:
   - `stg_ev_sales` (`power bi/power_query/stg_ev_sales.pq`) → **Right-click → uncheck Enable load**!
   - `Dim_Date` (`power bi/power_query/Dim_Date.pq`)
   - `Dim_Geography` (`power bi/power_query/Dim_Geography.pq`)
   - `Dim_Vehicle` (`power bi/power_query/Dim_Vehicle.pq`)
   - `Fact_EV_Sales` (`power bi/power_query/Fact_EV_Sales.pq`)
3. Click **Close & Apply**.

## Step 3 — Configure Model, Sort Rules & DAX

1. **Model View:** Verify the three `1 : *` Single-direction active relationships documented in `DATA_MODEL_SPEC.md`:
   - `Dim_Date[Date]` → `Fact_EV_Sales[Date]`
   - `Dim_Geography[State_Key]` → `Fact_EV_Sales[State_Key]`
   - `Dim_Vehicle[Vehicle_Key]` → `Fact_EV_Sales[Vehicle_Key]`
2. Right-click **`Dim_Date`** → **Mark as date table** → select `Date`.
3. Apply **Sort by column**, **Data Category**, **Do not summarize**, and **Hide in report view** settings from `DATA_MODEL_SPEC.md`.
4. Create **`Vehicle Hierarchy`** on `Dim_Vehicle`: `Vehicle_Category` → `Vehicle_Type_Display` → `Vehicle_Class_Display`.
5. **Home → Enter Data** → create empty table named **`_Measures`**.
6. Create every measure from `power bi/dax/measures.dax`, assign Display Folders and Format Strings, then hide `Column1` in `_Measures`.

## Step 4 — Global Canvas Shell & Navigation Rail

For **each of the 4 pages**:
1. **Canvas settings:** Custom **`1920 × 1080`**, Display option **`Fit to page`**.
2. **Canvas background:** Browse to matching SVG in `power bi/backgrounds/`, set **Image fit = Fit**, **Transparency = 0%**.
3. **Left Nav Buttons (`x=12, w=176, h=44`):**
   - `Market Overview` (`y=108`) → Page navigation to Page 1
   - `Geographic Intel` (`y=160`) → Page navigation to Page 2
   - `Vehicle Intel` (`y=212`) → Page navigation to Page 3
   - `Growth & Trends` (`y=264`) → Page navigation to Page 4
   *(Transparent fill, no border, active page bold white `#F1F5F9`, inactive `#94A3B8`.)*
4. **Top Header Strip (`y=16, h=64`):**
   - Page Title textbox (`x=224, y=14, w=720, h=42`, `Segoe UI Bold 22pt`, `#F8FAFC`)
   - Dynamic subtitle card/textbox (`x=224, y=56, w=760, h=28`, measure `[Period Subtitle]`, `10pt`, `#94A3B8`)
   - **Global Dropdown Slicers (`y=20, h=56` — Sync across all 4 pages):**
     - `Dim_Date[Year]` (`x=1180, w=160`) — *Filter slicer to 2014–2023 on annual pages, or expose `Year_Type`*
     - `Dim_Geography[Region]` (`x=1356, w=170`)
     - `Dim_Vehicle[Vehicle_Category]` (`x=1542, w=190`)
     - `Dim_Vehicle[Is_Core_Category]` (`x=1748, w=148`) — optional toggle to hide `Others`

---

## Step 5 — Page-by-Page Visual Coordinates (`1920 × 1080`)

*(Set visual background & border OFF on visuals sitting inside SVG card frames so the SVG frames render crisply without double borders — leave `visualHeader`, `title`, and `padding` ON.)*

### Page 1: `India EV Market Overview` (`page1_overview.svg`)

| Visual | Position `(x, y, w × h)` | Fields & Key Settings |
| :--- | :--- | :--- |
| KPI 1 — Total EV Sales | `(232, 122, 305×108)` | `cardVisual`: `[Total EV Sales]`, ref label: `"2014 – Jan 2024"` |
| KPI 2 — Complete Years (2014–23) | `(569, 122, 305×108)` | `cardVisual`: `[Annual EV Sales]`, ref label: `"120 full months"` |
| KPI 3 — Active States | `(906, 122, 305×108)` | `cardVisual`: `[Total States Covered]`, ref label: `"Top: " & [Leading State Label]` |
| KPI 4 — Active Vehicle Classes | `(1243, 122, 305×108)` | `cardVisual`: `[Active Vehicle Classes]`, ref label: `"of 73 classes"` |
| **KPI 5 — Jan 2024 Snapshot** | `(1580, 122, 308×108)` | `cardVisual`: `[Jan 2024 EV Sales]`, ref label: **`[January YoY Growth %]`** (`#14B8A6`) — *clearly titled `"Jan 2024 (Partial Year)"`* |
| Annual EV Sales Trend | `(232, 264, 1064×392)` | `lineClusteredColumnComboChart` or `areaChart`: X=`Dim_Date[Year]` (**Filter `Is_Complete_Year = TRUE`, sort `Year` Ascending!**), Y=`[Annual EV Sales]`, Line=`[Full-Year YoY Growth %]`, Data labels ON |
| Sales Mix by Category | `(1328, 264, 560×392)` | `donutChart`: Legend=`Dim_Vehicle[Vehicle_Category]`, Values=`[Total EV Sales]`, center callout label ON, consistent palette (`2W=#38BDF8`, `3W=#14B8A6`, `4W=#6366F1`, `Bus=#A78BFA`, `Others=#64748B`) |
| Top 8 States | `(232, 688, 812×360)` | `clusteredBarChart`: Y=`Dim_Geography[State_Display_Name]` (**Top 8 by `[Total EV Sales]`**), X=`[Total EV Sales]`, Tooltip=`[State Share %]` + `[January YoY Growth %]` |
| Annual Category Mix | `(1076, 688, 812×360)` | `stackedColumnChart`: X=`Dim_Date[Year]` (**`Is_Complete_Year = TRUE`, sort `Year` Ascending!**), Legend=`Dim_Vehicle[Vehicle_Category]`, Y=`[Annual EV Sales]` |

### Page 2: `Geographic Intelligence` (`page2_geography.svg`)

| Visual | Position `(x, y, w × h)` | Fields & Key Settings |
| :--- | :--- | :--- |
| KPI 1 — Leading State | `(232, 122, 390×96)` | `cardVisual`: `[Leading State Label]` + ref `[State Share %]` |
| KPI 2 — Top 5 States Share | `(654, 122, 390×96)` | `cardVisual`: `[Top 5 States Share %]` |
| KPI 3 — States > 100K Sales | `(1076, 122, 390×96)` | `cardVisual`: `[States Above 100K]` |
| KPI 4 — Active States | `(1498, 122, 390×96)` | `cardVisual`: `[Total States Covered]` (`"Excl. Telangana & Lakshadweep"`) |
| **India EV Sales Map** | `(232, 252, 784×504)` | `azureMap` (dark canvas style): Location=`Dim_Geography[State_Map_Name]`, **Size=`[Total EV Sales]`**, Tooltip=`[State Share %]`, `[State Rank]`, `[January YoY Growth %]`. Add small subtitle note: *"Telangana & Lakshadweep absent from source dataset."* |
| Top 10 States Ranked | `(1048, 252, 840×236)` | `clusteredBarChart`: Y=`State_Display_Name` (Top 10), X=`[Total EV Sales]`, sorted descending |
| Category Mix by Top 10 States | `(1048, 520, 840×236)` | `hundredPercentStackedBarChart`: Y=`State_Display_Name` (Top 10), Legend=`Vehicle_Category`, X=`[Total EV Sales]` |
| State Performance Matrix | `(232, 788, 1656×260)` | `tableEx`: `State_Display_Name`, `Region`, `State_Or_UT`, `[State Rank]`, `[Total EV Sales]`, `[State Share %]`, `[Jan 2023 EV Sales]`, `[Jan 2024 EV Sales]`, `[January YoY Growth %]` (conditional color `[Jan YoY Color]`), `[Active Sales Records]` |

### Page 3: `Vehicle Intelligence` (`page3_vehicle.svg`)

| Visual | Position `(x, y, w × h)` | Fields & Key Settings |
| :--- | :--- | :--- |
| KPI 1 — Leading Category | `(232, 122, 390×96)` | `cardVisual`: `[Leading Category Label]` (`2-Wheelers`, `50.31%`) |
| KPI 2 — Active Vehicle Classes | `(654, 122, 390×96)` | `cardVisual`: `[Active Vehicle Classes]` (`46 / 73`) |
| KPI 3 — Active Sales Records | `(1076, 122, 390×96)` | `cardVisual`: `[Active Sales Records]` (`14,062`) |
| KPI 4 — Zero-Sales Records % | `(1498, 122, 390×96)` | `cardVisual`: `[Zero Sales %]` (`85.5%`) |
| Category → Type → Class Flow | `(232, 252, 824×382)` | `decompositionTreeVisual` (Analyze=`[Total EV Sales]`, Explain by=`Vehicle_Category`, `Vehicle_Type_Display`, `Vehicle_Class_Display`) OR `treemap` |
| Sales by Vehicle Type | `(1088, 252, 800×382)` | `clusteredBarChart`: Y=`Dim_Vehicle[Vehicle_Type_Display]`, X=`[Total EV Sales]`, Tooltip=`[Category Share %]` |
| Annual Category Share (100%) | `(232, 666, 884×382)` | `hundredPercentStackedColumnChart`: X=`Dim_Date[Year]` (**`Is_Complete_Year = TRUE`, sort `Year` Ascending!**), Legend=`Vehicle_Category`, Y=`[Annual EV Sales]` |
| Vehicle Class Detail Table | `(1148, 666, 740×382)` | `tableEx`: `Vehicle_Category`, `Vehicle_Type_Display`, `Vehicle_Class_Display`, `Has_Ever_Sold`, `[Total EV Sales]`, `[Sales Contribution Percentage]`, `[Active Sales Records]`, `[Zero Sales %]` — add mini slicer for `Has_Ever_Sold = True` |

### Page 4: `Growth & Market Trends` (`page4_trends.svg`)

| Visual | Position `(x, y, w × h)` | Fields & Key Settings |
| :--- | :--- | :--- |
| KPI 1 — CAGR (2014–2023) | `(232, 122, 390×96)` | `cardVisual`: `[CAGR 2014-2023]` (`+104.9%`, 9 full intervals) |
| KPI 2 — Best Complete Year | `(654, 122, 390×96)` | `cardVisual`: `2023` (`1,525,179` units, `+48.8% YoY`) |
| **KPI 3 — Jan 2024 vs Jan 2023** | `(1076, 122, 390×96)` | `cardVisual`: `[Jan 2024 EV Sales]` (`143,182` vs `102,839`) |
| **KPI 4 — January YoY Growth** | `(1498, 122, 390×96)` | `cardVisual`: `[January YoY Growth %]` (`+39.2%` / `+40,343` units) |
| Full-Year Sales & YoY % | `(232, 252, 964×382)` | `lineClusteredColumnComboChart`: X=`Dim_Date[Year]` (**`Is_Complete_Year = TRUE`, sort `Year` Ascending!**), Column=`[Annual EV Sales]`, Line=`[Full-Year YoY Growth %]` |
| Like-for-Like Jan YoY by Category | `(1228, 252, 660×382)` | `clusteredBarChart`: Y=`Dim_Vehicle[Vehicle_Category]`, X1=`[Jan 2023 EV Sales]` (`#64748B`), X2=`[Jan 2024 EV Sales]` (`#14B8A6`), Tooltip=`[January YoY Growth %]` — *visually isolates partial 2024!* |
| Seasonality Heatmap Matrix | `(232, 666, 964×382)` | `pivotTable`: Rows=`Dim_Date[Year]` (`2014–2024` clearly showing only `Jan` populated for `2024`!), Columns=`Dim_Date[Month_Short]` (**sorted by `Month_Number`**), Values=`[Monthly EV Sales]`, Conditional background `#0F1A2E` → `#1D4ED8` → `#14B8A6` |
| Monthly Trajectory (2020–2024) | `(1228, 666, 660×240)` | `lineChart`: X=`Dim_Date[Month_Short]` (**sorted by `Month_Number` `1→12` Ascending!**), Legend=`Dim_Date[Year]` (filter `Year >= 2020`), Y=`[Monthly EV Sales]` |
| Data Coverage & Caveats Card | `(1228, 922, 660×126)` | Styled `textbox` summarizing: `2024 = Jan only (excl. from annual YoY)` · `85.5% zero-sales rows (27 unsold classes)` · `Absent: Telangana, Lakshadweep` · `Missing months: Ladakh (2020-05), Puducherry (2020-04)` |

## Step 6 — Optional Tooltip Report Page

Create hidden page `Tooltip_Summary` (`320 × 200`, Page Info → Allow use as tooltip = ON, `#0B1426` dark navy bg + `#38BDF8` border) displaying:
- Title: hovered State / Category
- `[Total EV Sales]`, `[Sales Contribution Percentage]`, `[Jan 2024 EV Sales]`, `[January YoY Growth %]`
- Bind on Page 1 bars, Page 2 map, and Page 3 treemap.

## Step 7 — Save & Validate

Save as **`power bi/India_EV_Sales_Analytics_Premium.pbix`**, then check off every item in `power bi/docs/VALIDATION_CHECKLIST.md`.
