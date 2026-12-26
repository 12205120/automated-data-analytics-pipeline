# Methodology

## 1. Analytical Scope
This study performs **descriptive and diagnostic analysis** of monthly electric vehicle (EV) sales/registration records in India across `34` States/UTs and `73` vehicle classes from **January 2014 through January 2024**. No causal inference, predictive forecasting, or external economic modeling is claimed.

## 2. ETL & Data Preparation Pipeline
1. **Inspection (`src/inspect_data.py`):** Verifies raw row count (`96,845`), column names, dtypes, null counts, and exact duplicates.
2. **Quality Profiling (`src/profile_data.py`):** Executes 10 automated checks covering `%d-%m-%Y` date parsing, year-vs-date agreement, unique months, state count, vehicle category/type domains, summary statistics, negative sales, and zero-sales counts.
3. **Transformation (`src/clean_data.py` / `src/etl_pipeline.py`):**
   - Strips header and text whitespace.
   - Enforces strict `int64` (`Year`, `EV_Sales_Quantity`) and `datetime` (`Date`, converted to ISO `YYYY-MM-DD`).
   - Normalizes `Month` to lowercase 3-letter tokens and derives `Month_Number` (`1`–`12`).
   - Validates zero invalid months, zero nulls, zero negative quantities, and zero `Year != Date.year` mismatches.
   - **Retains zero-sales records** intentionally so the panel structure of reported state–month–class observations remains intact and auditable.
4. **Relational Persistence (`sql/create_tables.sql`, `src/load_to_mysql.py`, `src/etl_pipeline.py`):** Loads cleaned records into MySQL `ev_analytics.ev_sales` transactionally (`chunksize=1000`, `method="multi"`) with duplicate-load protection and post-load row-count verification.

## 3. Time-Comparison Methodology (Avoiding the Partial-2024 Distortion)
Because `2024` contains **January only** (`860` rows, `143,182` units) while `2014`–`2023` each contain all `12` months:
- **Annual trend charts and YoY growth** filter strictly to **`Is_Complete_Year = TRUE` (`2014–2023`)**.
- **CAGR (`2014–2023`)** uses `9` complete annual intervals: `(1,525,179 / 2,392)^(1/9) - 1 = 104.94%`.
- **2024 performance** is displayed **separately** using a **like-for-like January comparison**: Jan 2024 (`143,182`) vs. Jan 2023 (`102,839`) = **`+40,343` units (`+39.23%`)**.

## 4. Sparsity & Zero-Sales Handling
`82,783` of `96,845` rows (`85.48%`) record `EV_Sales_Quantity = 0`. Zero-sales records represent reported state–month–class combinations with zero recorded EV units — **distinct from missing observations** (e.g., `Telangana` and `Lakshadweep` being completely absent from the dataset, or `Ladakh` missing `2020-05` and `Puducherry` missing `2020-04`). Accordingly, both overall row count (`96,845`) and active-record count (`14,062`) plus positive-record average (`255.57` vs. diluted overall mean `37.11`) are tracked explicitly.

## 5. Verification & Reconciliation
All Power BI DAX measures are cross-checked against independent Python computations (`src/validate_metrics.py`, `tests/test_pipeline.py`) and live queries executed via read-only `@microsoft/powerbi-modeling-mcp` against the refreshed VertiPaq engine.
