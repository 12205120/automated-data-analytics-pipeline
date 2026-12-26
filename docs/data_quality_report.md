# Data Quality Report

**Dataset:** `Data/raw/india_ev_sales.csv` & `Data/processed/india_ev_sales_cleaned.csv`  
**Total Records:** `96,845` | **Total EV Sales:** `3,593,811` | **Period:** `2014-01-01` – `2024-01-01` (`121` months)

## 1. Automated Integrity Checks (All Passed)

| Check | Raw CSV | Cleaned CSV | Status |
| :--- | :---: | :---: | :---: |
| Missing / `NaN` / empty cells | `0` | `0` | PASS |
| Leading / trailing / double whitespace | `0` | `0` | PASS |
| Non-ASCII characters in text columns | `0` | `0` | PASS |
| Invalid dates (`%d-%m-%Y` / ISO) | `0` | `0` | PASS |
| `Year` vs. `Date.year` mismatches | `0` | `0` | PASS |
| `Month` / `Month_Number` vs. `Date.month` mismatches | `0` | `0` | PASS |
| Negative `EV_Sales_Quantity` values | `0` | `0` | PASS |
| Exact full-row duplicates | `0` | `0` | PASS |
| Business-key duplicates on `(Date, State, Vehicle_Class)` | `0` | `0` | PASS |
| Case / punctuation collisions in categoricals | `0` | `0` | PASS |
| Hierarchy conflicts (`Class → Type → Category`) | `0` | `0` | PASS |
| Raw vs. cleaned total sales reconciliation | `3,593,811` | `3,593,811` | PASS |

## 2. Analytical Caveats & Known Limitations

### 2.1 Partial Final Year (`2024`)
- `2014`–`2023` each include **12** complete months.
- **`2024` includes January only (`860` rows, `143,182` sales).**
- Naive full-year YoY (`143,182` vs. `1,525,179` in 2023) falsely displays **`-90.61%`**.
- Like-for-like **January 2024 vs. January 2023** (`143,182` vs. `102,839`) is **`+39.23%`**.

### 2.2 Zero-Sales Sparsity vs. Missing Observations
- **Zero-sales records (`EV_Sales_Quantity = 0`):** `82,783` rows (**`85.48%`**).
- **Positive-sales records (`EV_Sales_Quantity > 0`):** `14,062` rows (**`14.52%`**).
- Overall mean (`37.11`), median (`0`), and 75th percentile (`0`) are heavily skewed toward zero; positive-only mean is **`255.57`** (median **`12.00`**, max **`20,584`** in Uttar Pradesh, `e-rickshaw(p)`, Aug 2023).
- `Others` accounts for **`54,423` rows (`56.20%` of the table)** yet only **`8,612` sales (`0.24%` of total units)** — **`97.94%`** zero rows.
- **`27` of `73` `Vehicle_Class` values** (`10,336` rows, including `educational institution bus` / `INSTITUTION BUS`) recorded **zero total sales** across the entire period.

### 2.3 Geographic & Temporal Gaps (Missing Observations)
- **`34` States/UTs present** out of India's 28 states + 8 UTs (`DNH and DD` merged = 35): **`Telangana`** and **`Lakshadweep`** are completely absent from the source dataset.
- Two territories have `120 / 121` months:
  - **`Ladakh`** is missing **`2020-05`**.
  - **`Puducherry`** is missing **`2020-04`**.
- Monthly row counts vary (`min = 416` in `2020-05`, `max = 933` in `2020-03`, `median = 804`).

### 2.4 Raw Category Naming Quirks
Raw keys are preserved verbatim for ETL traceability; clean display labels are created in `Dim_Vehicle` and `Dim_Geography`:
- `'DNH and DD'` → `Dadra & Nagar Haveli and Daman & Diu` (TopoJSON: `Dadra and Nagar Haveli and Daman and Diu`)
- `'Andaman & Nicobar Island'` → `Andaman & Nicobar Islands` (TopoJSON: `Andaman and Nicobar Islands`)
- `'snorked ladders'` → `Snorkel Ladders` (apparent source typo; `30` rows, `0` sales)
- Parenthetical spacing & abbreviations standardized in `Vehicle_Class_Display` (`'e-rickshaw(p)'`, `'e-rickshaw with cart (g)'`, `'excavator (nt)'`, `'m-cycle/scooter'`).
