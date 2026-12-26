# Project Architecture

## End-to-End Analytics Pipeline

The **Automated Data Analytics Pipeline — India EV Sales Analytics** project separates data ingestion/cleaning, relational storage, semantic modeling, and interactive reporting into clear layers:

```mermaid
flowchart TB
    subgraph L1["1. Source Layer"]
        RAW["Data/raw/india_ev_sales.csv<br/>96,845 rows | 8 columns"]
    end

    subgraph L2["2. Python ETL & QA Layer"]
        INS["src/inspect_data.py<br/>Schema & duplicate scan"]
        PRO["src/profile_data.py<br/>10-point quality audit"]
        CLN["src/clean_data.py / src/etl_pipeline.py<br/>Typing, dates, Month_Number, validation"]
        VAL["src/validate_metrics.py<br/>KPI reconciliation"]
    end

    subgraph L3["3. Curated Data & Storage Layer"]
        CSV["Data/processed/india_ev_sales_cleaned.csv<br/>96,845 rows | 9 columns"]
        SQL[("MySQL: ev_analytics.ev_sales<br/>sql/create_tables.sql & analysis_queries.sql")]
    end

    subgraph L4["4. Power BI Semantic Model (TMDL)"]
        STG["stg_ev_sales (M Staging)<br/>p_SourceMode = CSV | MySQL"]
        DIMD["Dim_Date (4,018 days)"]
        DIMG["Dim_Geography (34 States/UTs)"]
        DIMV["Dim_Vehicle (73 Classes)"]
        FACT["Fact_EV_Sales (96,845 rows)"]
        MEAS["_Measures (34 DAX measures)"]
    end

    subgraph L5["5. Power BI Report Layer (PBIR 1280×720)"]
        P1["India EV Market Overview"]
        P2["Geographic Intelligence<br/>(Offline India Shape Map)"]
        P3["Vehicle Intelligence"]
        P4["Growth & Market Trends"]
    end

    RAW --> INS & PRO & CLN
    CLN --> CSV
    CLN --> SQL
    CSV --> VAL
    CSV --> STG
    SQL -. "1-parameter switch" .-> STG
    STG --> DIMD & DIMG & DIMV & FACT
    DIMD & DIMG & DIMV --> FACT
    FACT --> MEAS
    MEAS --> P1 & P2 & P3 & P4
```

## Architectural Design Choices

1. **Star Schema over Flat Table / Snowflake:** Replacing the original single flat table with `Fact_EV_Sales` + 3 conformed dimensions (`Dim_Date`, `Dim_Geography`, `Dim_Vehicle`) improves VertiPaq compression, eliminates ambiguous filters, and supports single-hop slicing. `Dim_Vehicle` keeps all 3 strict hierarchy levels (`Vehicle_Category → Vehicle_Type → Vehicle_Class`) in one table rather than snowflaking.
2. **Source-Agnostic Staging (`stg_ev_sales`):** Power Query parameters (`p_SourceMode`, `p_CsvFilePath`, `p_MySqlServer`, `p_MySqlDatabase`) isolate connection details. The project defaults to `"CSV"` for portability and supports switching to `"MySQL"` with zero visual or DAX changes.
3. **Offline India Shape Map:** Replaced Azure Maps (blocked by organisational tenant geographic-boundary policy) with Power BI's native offline `shapeMap` visual bound to a verified 36-state TopoJSON (`india_states_topo.json`, `46,283` bytes), sending zero data to external mapping APIs.
4. **Source-Control-Friendly PBIP (TMDL + PBIR):** Storing the semantic model as plain-text `.tmdl` files and report pages/visuals as modular `.json` files enables Git diffs, automated CI validation (`tests/test_pipeline.py`), and repeatable audits.
5. **Non-Destructive Engineering:** `sql/create_tables.sql` uses `IF NOT EXISTS` only, and the original `power bi/India_EV_Sales_Analytics.pbix` backup remains untouched.
