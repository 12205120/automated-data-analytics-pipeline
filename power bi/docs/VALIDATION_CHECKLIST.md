# Validation Checklist — Power BI vs. Source Data Reconciliation

All reference values below were generated directly from `Data/processed/india_ev_sales_cleaned.csv` using `python src/validate_metrics.py`. Check off every value in Power BI Desktop before publishing.

## 1. Headline KPI Checks

| DAX Measure | Expected Value | Power BI Verified |
| :--- | :---: | :---: |
| `[Total EV Sales]` | `3,593,811` | [ ] |
| `[Annual EV Sales]` *(2014–2023 only)* | `3,450,629` | [ ] |
| `[Jan 2024 EV Sales]` *(partial 2024)* | `143,182` | [ ] |
| `[Jan 2023 EV Sales]` | `102,839` | [ ] |
| `[January YoY Growth]` | `+40,343` | [ ] |
| `[January YoY Growth %]` | `+39.23%` (`+39.2%`) | [ ] |
| `[Total Records]` | `96,845` | [ ] |
| `[Active Sales Records]` | `14,062` (`14.52%`) | [ ] |
| `[Zero Sales Records]` | `82,783` (`85.48%`) | [ ] |
| `[Active Vehicle Classes]` | `46` *(of 73)* | [ ] |
| `[Total States Covered]` | `34` | [ ] |
| `[States Above 100K]` | `11` | [ ] |
| `[Avg Sales per Active Record]` | `255.57` (`255.6`) | [ ] |
| `[Peak Single-Record Sales]` | `20,584` | [ ] |
| `[CAGR 2014-2023]` | `+104.94%` (`+104.9%`) | [ ] |
| `[Avg Monthly EV Sales]` *(121 mo)* | `29,700.92` | [ ] |
| Peak Month (`2023-05`) | `158,131` | [ ] |
| Lowest Month (`2014-06`) | `149` | [ ] |

## 2. Annual EV Sales (Complete Years 2014–2023 Only)

| Year | Expected Sales | YoY Diff | Full-Year YoY % | Verified |
| :---: | ---: | ---: | ---: | :---: |
| 2014 | `2,392` | — | `BLANK()` | [ ] |
| 2015 | `7,805` | `+5,413` | `+226.30%` | [ ] |
| 2016 | `49,855` | `+42,050` | `+538.76%` | [ ] |
| 2017 | `87,420` | `+37,565` | `+75.35%` | [ ] |
| 2018 | `130,254` | `+42,834` | `+49.00%` | [ ] |
| 2019 | `166,819` | `+36,565` | `+28.07%` | [ ] |
| 2020 | `124,684` | `-42,135` | `-25.26%` | [ ] |
| 2021 | `331,498` | `+206,814` | `+165.87%` | [ ] |
| 2022 | `1,024,723` | `+693,225` | `+209.12%` | [ ] |
| 2023 | `1,525,179` | `+500,456` | `+48.84%` | [ ] |
| **2024** | **Excluded from annual total** | *(Jan only: `143,182`)* | **`BLANK()` on full-yr YoY** | [ ] |

## 3. Vehicle Category & Contribution % Checks

| Category | Total Sales | Share % | Jan 2023 | Jan 2024 | Jan YoY % | Verified |
| :--- | ---: | ---: | ---: | ---: | ---: | :---: |
| `2-Wheelers` | `1,808,105` | `50.31%` | `64,678` | `81,343` | `+25.77%` | [ ] |
| `3-Wheelers` | `1,620,310` | `45.09%` | `34,493` | `52,922` | `+53.43%` | [ ] |
| `4-Wheelers` | `149,775` | `4.17%` | `3,438` | `7,968` | `+131.76%` | [ ] |
| `Others` | `8,612` | `0.24%` | `91` | `443` | `+386.81%` | [ ] |
| `Bus` | `7,009` | `0.20%` | `139` | `506` | `+264.03%` | [ ] |

## 4. Top 5 States Reconciliation

| Rank | State | Total Sales | Share % | Jan 2023 | Jan 2024 | Jan YoY % | Verified |
| :---: | :--- | ---: | ---: | ---: | ---: | ---: | :---: |
| 1 | `Uttar Pradesh` | `732,074` | `20.37%` | `16,797` | `27,833` | `+65.70%` | [ ] |
| 2 | `Maharashtra` | `401,535` | `11.17%` | `15,450` | `18,745` | `+21.33%` | [ ] |
| 3 | `Karnataka` | `315,498` | `8.78%` | `11,016` | `14,191` | `+28.82%` | [ ] |
| 4 | `Delhi` | `268,538` | `7.47%` | `5,576` | `7,067` | `+26.74%` | [ ] |
| 5 | `Rajasthan` | `228,573` | `6.36%` | `6,419` | `7,435` | `+15.83%` | [ ] |
| — | **Top 5 Combined** | **`1,946,218`** | **`54.15%`** | — | — | — | [ ] |

## 5. UX, Chronological Sorting & Safety QA

- [ ] Original `power bi/India_EV_Sales_Analytics.pbix` SHA-256 unchanged (`CED2A605C383D0CAB3CA7DD1A503E4D706ED5B95D46EFEBED8F816D7A549E74D`).
- [ ] All time-series charts (`Year`, `Month_Short`, `Year_Month`) sorted **chronologically ascending** (NOT by Sales descending!).
- [ ] `Jan 2024` is visually labeled **partial year (1/12 months)** and never plotted as a complete year.
- [ ] India map binds `Dim_Geography[State_Map_Name]` + **Size = `[Total EV Sales]`** and notes `Telangana` & `Lakshadweep` absence.
- [ ] Zero overlapping visuals, zero empty textboxes, zero untitled charts, consistent dark-navy + electric-blue/teal theme across all 4 pages.
- [ ] Navigation buttons and synced slicers work across all 4 pages.
- [ ] Auto Date/Time is disabled and `Dim_Date` is marked as Date Table.
