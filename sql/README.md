# SQL Analysis – BigBasket Telangana and Andhra Pradesh

## Project Overview
This folder contains SQL queries used to analyse BigBasket order cancellations across Telangana and Andhra Pradesh for two periods:

- **Period 1:** August–September 2026
- **Period 2:** October–November 2026

## SQL Files and Their Purpose

| File | Purpose |
|---|---|
| `01_periods.sql` | Compares cancellation rates between P1 and P2. |
| `02_by_store.sql` | Analyses cancellations store-wise. |
| `03_by_channel.sql` | Compares cancellations by customer sign-up channel. |
| `04_store_type_channel.sql` | Analyses sign-up channels across Dark Stores and Retail Outlets. |
| `05_vs_company.sql` | Identifies stores with cancellation rates above the company rate. |
| `06_never_ordered.sql` | Identifies customers who have never placed an order using `NOT EXISTS`. |
| `07_high_spenders.sql` | Identifies registered customers whose delivered spending is above the average. |

## Key Findings

- Total clean orders: **1,587**
- Period 1 cancellation rate: **5.86%**
- Period 2 cancellation rate: **13.64%**
- Cancellation rate increased by **7.78 percentage points**.
- Vijayawada Central had a Period 2 cancellation rate of **28.00%**.
- The website sign-up group recorded 86 cancellations out of 275 orders in Period 2.
- 47 customers had never placed an order.
- 159 registered customers were identified as high spenders.

## Important Notes

- Duplicate order IDs and invalid order values were handled during data cleaning.
- Stores with fewer than 20 orders are treated as below the reliability threshold.
- Customer sign-up channel is not necessarily the channel used to place an order.
- The analysis identifies patterns and associations; it does not establish the cause of cancellations or assign blame to individuals.

## How to Run

Run the Python scripts from the main project folder using PowerShell:

```powershell
python run_sql.py
python run_sql_02.py
python run_sql_03.py
python run_sql_04.py
python run_sql_05.py
python run_sql_06.py
python run_sql_07.py
```

## Tools Used

- Python
- SQLite
- SQL
- Visual Studio Code