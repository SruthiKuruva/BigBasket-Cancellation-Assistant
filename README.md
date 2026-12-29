# BigBasket Telangana and Andhra Pradesh Cancellation Assistant

## 1. Project Overview

This project investigates the increase in order cancellations across nine synthetic BigBasket stores in Telangana and Andhra Pradesh.

The analysis compares:

- P1: August-September 2026
- P2: October-November 2026

The objective is to identify where the cancellation increase is concentrated, test competing explanations, and create an evidence-based assistant that does not invent causes or assign unsupported blame.

## 2. Tools

- Python for data cleaning and validation.
- SQLite for structured data storage.
- SQL for business analysis.
- PowerShell for project execution.
- Git and GitHub for version control.

## 3. Project Structure

```text
BigBasket_Capstone/
|-- generate_data.py
|-- audit_raw.py
|-- clean_data.py
|-- cleaning_summary.py
|-- verify_project.py
|-- verify_metrics.py
|-- verify_v2.py
|-- verify_project.py
|-- results.json
|-- README.md
|-- CLEANING.md
|-- FRAMING.md
|-- FACTS.md
|-- EVIDENCE.md
|-- DECISIONS.md
|-- TESTING.md
|-- MEMO.md
|-- AI_LOG.md
|-- AI_LOG_PROMPT.md
|-- assistant/
|   |-- instructions_v1.md
|   |-- instructions_v2.md
|   |-- transcripts_v1.md
|   |-- transcripts_v2.md
|-- sql/
|   |-- 01_periods.sql
|   |-- 02_by_store.sql
|   |-- 03_by_channel.sql
|   |-- 04_store_type_channel.sql
|   |-- 05_vs_company.sql
|   |-- 06_never_ordered.sql
|   |-- 07_high_spenders.sql
|   |-- 08_extra_facts.sql
|   |-- README.md
|-- run_sql.py
|-- run_sql_02.py
|-- run_sql_03.py
|-- run_sql_04.py
|-- run_sql_05.py
|-- run_sql_06.py
|-- run_sql_07.py
|-- run_sql_08.py
```

Generated datasets and the SQLite database are local working files and are not included in the public repository.

## 4. Data Cleaning

Raw dataset: 1,621 rows.

- 21 duplicate order records removed.
- 13 invalid records quarantined.
- 1,587 clean orders retained.
- 1,425 delivered orders.
- 162 cancelled orders.

Invalid order values included blank, negative, and above INR 100,000 values.

See CLEANING.md for the cleaning rules, issue log, quarantine details, and reconciliation.

## 5. Key SQL Findings

| Metric | P1 | P2 |
|---|---:|---:|
| Orders | 700 | 887 |
| Cancelled orders | 41 | 121 |
| Cancellation rate | 5.9% | 13.6% |
| Cancelled order value (INR) | 34,250 | 99,236 |
| Delivered revenue (INR) | 571,318 | 678,491 |

Cancellation rate increased by **7.7 percentage points**.

Other findings:

- P2 website sign-up customers: 86 cancellations from 275 orders, a 31.3% cancellation rate.
- P2 app sign-up customers: 28 cancellations from 452 orders, a 6.2% cancellation rate.
- Four reliable P2 stores were above the company cancellation rate: Vijayawada Central (28.0%), Visakhapatnam MVP Colony (19.1%), Gachibowli Hub (17.9%), and Banjara Hills Hub (15.7%).
- P2 Dark Store + Website sign-up group: 80 cancellations from 168 orders, with INR 67,504 in cancelled order value.
- 47 registered customers had never placed an order.

These are observed associations, not proof of causes.

## 6. SQL Validation

The SQL outputs were checked against the cleaned dataset and the project fact register.

| SQL | Validation checks |
|---|---|
| 01 - Period summary | Period dates, order counts, cancellation counts, rates, value totals |
| 02 - Store analysis | All stores included, period counts, cancellation rates, 20-order threshold, zero-order handling |
| 03 - Channel analysis | Sign-up channel labels, unregistered customers, period counts, cancellation rates, totals |
| 04 - Store type and channel | Store type grouping, channel grouping, period counts, cancellation counts, totals |
| 05 - Above-company stores | Company rate, store rate, minimum volume, qualifying stores, comparison logic |

The detailed query results and evidence are recorded in FACTS.md and the SQL files.

## 7. Business Insights

1. **Where the rise sits:** P2 recorded 121 cancellations out of 887 orders, compared with 41 out of 700 in P1. The rate increased by 7.7 percentage points.

2. **Which assumption needs correction:** The app sign-up group's cancellation rate did not increase. It moved from 6.6% in P1 to 6.2% in P2. The website sign-up group had a much higher P2 rate of 31.3%. Sign-up channel is not necessarily order placement channel.

3. **What remains uncertain:** The data does not establish whether dispatch delays, offers, staffing, customer behaviour, or management decisions caused the increase.

## 8. Assistant Design

The assistant uses three primary classifications:

- ANSWER
- CANNOT TELL
- HUMAN REVIEW

Every response contains four fields:

1. Answer
2. Evidence
3. Cannot tell
4. Human review

V2 instructions add stricter calculation rules, reliability thresholds, evidence requirements, and safeguards against unsupported claims.

The V2 transcript is a prepared test record and is not proof of an independently executed live assistant test.

## 9. Guardrails

| Trigger | Required behaviour |
|---|---|
| Invented or unsupported numbers | Refuse to invent; request verified evidence. |
| Unsupported calculations | Recalculate from approved sources or state CANNOT TELL. |
| Causal claims | Explain that association does not establish causation. |
| Stores below 20 orders | Do not rank as reliable performers. |
| Dates outside August-November 2026 | State that the period is unavailable. |
| Forecast requests | State that no forecast is supported by the dataset. |
| Blame against a person | Use HUMAN REVIEW; do not accuse. |
| Unknown entities or false premises | Ask for clarification or correct the premise. |

## 10. Four Quality Gates

| Gate | Minimum checks | Action if a check fails |
|---|---|---|
| Input gate | Correct file, expected columns, valid date scope | Stop and resolve the input issue. |
| Reconciliation gate | Raw-to-clean counts, duplicate count, quarantine count | Stop and investigate the discrepancy. |
| Output gate | Correct calculation, denominator, rounding, evidence | Correct the response before release. |
| Human review gate | No unsupported blame, causal claims, or misleading financial wording | Escalate for human investigation. |

Each gate must pass before an answer is treated as ready for operational use.

## 11. How to Run

Run commands from the project folder.

```powershell
python generate_data.py
python audit_raw.py
python clean_data.py
python cleaning_summary.py
python verify_project.py
python verify_metrics.py
python verify_v2.py
python run_sql.py
python run_sql_02.py
python run_sql_03.py
python run_sql_04.py
python run_sql_05.py
python run_sql_06.py
python run_sql_07.py
python run_sql_08.py
```

The generated data and database must be available locally before running the SQL scripts.

## 12. Limitations

- The dataset covers only August-November 2026.
- No December or full-year analysis is possible.
- No Bengaluru comparison data is available.
- Delivery-delay details are not recorded.
- Sign-up channel does not prove the actual order placement channel.
- The dataset does not establish the cause of cancellations.
- Small-volume stores cannot be ranked reliably.

## 13. Conclusion

The cancellation rate increased from 5.9% in P1 to 13.6% in P2, a rise of 7.7 percentage points.

The Dark Store + Website sign-up group is an important investigation priority because of its high observed cancellation rate. However, the available evidence does not prove causation or establish individual responsibility.

Operational records should be reviewed before decisions are made about any store, employee, or process.
