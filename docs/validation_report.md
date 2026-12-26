# Validation Report Summary

Detailed live Power BI reconciliation output is maintained in [power bi/docs/VALIDATION_REPORT.md](../power%20bi/docs/VALIDATION_REPORT.md). This summary highlights verified automated and live checks.

| Validation Area | Method | Verified Result | Status |
| :--- | :--- | :--- | :---: |
| Raw & cleaned CSV reconciliation | `src/validate_metrics.py` + `tests/test_pipeline.py` | `96,845` rows, `3,593,811` units, `0` nulls/negatives/dups | PASS |
| Live Power BI DAX KPIs | Read-only `@microsoft/powerbi-modeling-mcp` (`localhost:57857`) | Exact match on all 28 tested KPIs, 2014–2024 annual table, 5 categories, Top 10 states | PASS |
| Complete-year / Jan 2024 separation | Live DAX `ADDCOLUMNS(SUMMARIZE(...))` | `2024` returns `BLANK()` on `[Annual EV Sales]` & `[Full-Year YoY Growth %]`; Jan YoY = **`+39.23%`** | PASS |
| Star Schema grain & 3-column join | Live DAX orphan/null/duplicate queries | `96,845` distinct `(Date, State_Key, Vehicle_Key)`, `0` NULL FKs, `0` orphans | PASS |
| `State Rank` measure fix | MCP TMDL inspection + live audit | Fixed `RANKX(ALLSELECTED(Dim_Geography), ...)` for both `State_Display_Name` and `State_Map_Name` | PASS |
| PBIR visual types & layout (`1280×720`) | Automated Python validator & `tests/test_pipeline.py` | `70/70` visuals valid, `0` `stackedColumnChart`, `0` `azureMap`, `0` overlaps, `0` empty textboxes, `0` missing titles | PASS |
| Offline India Shape Map | TopoJSON integrity script | `36` geometries, `0` bad arc indices/coords, `34/34` exact match to `Dim_Geography[State_Map_Name]` | PASS |
| Theme padding clipping fix | Screenshot diagnosis + `india_ev_dark_theme.json` | Global padding `10/10/14/14` → `4/4/6/6`, `textbox=0`, header `80px`, slicers `h=62` | PASS |
| SQL DDL non-destructive check | `tests/test_pipeline.py` | `CREATE TABLE IF NOT EXISTS`, `PRIMARY KEY`, `0` `DROP`/`TRUNCATE`/`DELETE` | PASS |
| Original PBIX backup integrity | SHA-256 hash | `CED2A605C383D0CAB3CA7DD1A503E4D706ED5B95D46EFEBED8F816D7A549E74D` (unchanged) | PASS |
| Final `India_EV_Sales_Analytics_Premium.pbix` save | Manual Desktop step required | No headless `.pbip → .pbix` CLI; save via **File → Save As** after final visual check | MANUAL |
| Committed PNG dashboard screenshots | Manual Desktop export required | Antigravity cannot capture native Windows Power BI screenshots; no mock images created | MANUAL |
