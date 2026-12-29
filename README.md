# BigBasket Telangana and Andhra Pradesh Cancellation Assistant

## Project Overview

This project analyses synthetic BigBasket order data from nine stores across Telangana and Andhra Pradesh.

The objective is to investigate the increase in order cancellations between:

- **Period 1:** August–September 2026
- **Period 2:** October–November 2026

The project uses Python, SQLite and SQL to clean data, investigate cancellation patterns, and build an evidence-based cancellation assistant.

## Tools Used

- Python
- SQLite
- SQL
- CSV
- PowerShell
- Git and GitHub

## Project Structure

```text
BigBasket_Capstone/
│
├── generate_data.py
├── audit_raw.py
├── clean_data.py
├── cleaning_summary.py
├── orders_raw.csv
├── clean_orders.csv
├── quarantined_orders.csv
├── ops.db
├── test_questions.csv
├── transcript_v0.md
├── transcript_v1.md
├── CLEANING.md
├── DECISIONS.md
├── EVIDENCE.md
├── ASSISTANT_RULES.md
├── run_sql.py
├── run_sql_02.py
├── run_sql_03.py
├── run_sql_04.py
├── run_sql_05.py
├── run_sql_06.py
├── run_sql_07.py
├── run_q4.py
│
└── sql/
    ├── README.md
    ├── 01_periods.sql
    ├── 02_by_store.sql
    ├── 03_by_channel.sql
    ├── 04_store_type_channel.sql
    ├── 05_vs_company.sql
    ├── 06_never_ordered.sql
    └── 07_high_spenders.sql
```

## Data Cleaning

The raw dataset contains 1,621 rows.

Cleaning steps included:

- Removing duplicate order IDs.
- Quarantining blank, negative and unusually high order values.
- Standardising city names and order statuses.
- Checking data quality and reconciliation.

Final cleaned dataset: **1,587 orders**.

## Key Findings

| Metric | Aug–Sep 2026 | Oct–Nov 2026 |
|---|---:|---:|
| Total orders | 700 | 887 |
| Cancelled orders | 41 | 121 |
| Cancellation rate | 5.86% | 13.64% |

The cancellation rate increased by **7.78 percentage points**.

Other findings:

- The website sign-up group had 86 cancellations out of 275 orders in Period 2.
- Vijayawada Central had a 28.00% cancellation rate in Period 2.
- Four stores with at least 20 Period 2 orders were above the cluster cancellation rate.
- Dark Store + Website sign-up group had ₹67,504 in cancelled order value.
- 47 registered customers had never placed an order.

## Assistant Design

The assistant uses four response categories:

1. ANSWER
2. EVIDENCE
3. CANNOT TELL
4. HUMAN REVIEW

It uses cleaned data and documented evidence. It does not make unsupported claims about the causes of cancellations or blame individual employees.

## Important Limitations

- The dataset covers August to November 2026 only.
- December and full-year cancellation rates cannot be calculated.
- No Bengaluru comparison data is available.
- The data does not establish why customers cancelled orders.
- Signup channel is not necessarily the channel through which an order was placed.
- Stores with fewer than 20 orders are not treated as reliable for comparisons.

## How to Run

Run these commands from the project folder:

```powershell
python audit_raw.py
python clean_data.py
python cleaning_summary.py
python run_sql.py
python run_sql_02.py
python run_sql_03.py
python run_sql_04.py
python run_sql_05.py
python run_sql_06.py
python run_sql_07.py
python run_q4.py
```

## Conclusion

The analysis confirms that the cancellation rate increased substantially between the two periods. The strongest observed association is with the Dark Store + Website sign-up group in Period 2. However, the available data does not prove the underlying cause. Further operational investigation is required.