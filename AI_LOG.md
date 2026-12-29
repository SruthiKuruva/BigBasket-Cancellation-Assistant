# AI Usage Log

## Project

BigBasket Telangana and Andhra Pradesh Cancellation Assistant

## Purpose

This log records the use of AI assistance during project development and validation.

## AI-Assisted Activities

|Activity|AI assistance|Human verification|
|-|-|-|
|Project planning|Helped organize the analysis workflow and deliverables.|Project requirements reviewed.|
|Data cleaning|Helped explain cleaning rules and document the process.|Python cleaning scripts and row counts checked.|
|SQL analysis|Helped draft and explain SQL queries.|Queries executed against ops.db.|
|Business interpretation|Helped distinguish observed patterns from unsupported causes.|Figures checked against SQL outputs.|
|Assistant design|Helped draft V1 and V2 instructions.|Rules reviewed against known data limitations.|
|Transcript testing|Helped prepare responses to 17 test questions.|Responses and key figures checked against the database.|
|Documentation|Helped draft README, audits, facts, framing, and memo content.|Files reviewed and saved in the project repository.|

## Verification Performed

* Database integrity check returned OK.
* Cleaned dataset contains 1,587 orders.
* Duplicate order IDs in the cleaned dataset: 0.
* P1 cancellation rate: 5.86% (41/700).
* P2 cancellation rate: 13.64% (121/887).
* Customers with no orders: 47.
* Mean order value: ₹871.64.
* Median order value: ₹596.
* P2 cancelled order value: ₹99,236.
* P2 Dark Store + Website cancelled order value: ₹67,504.
* Missing ratings: 563.
* Cancelled orders with a delivery date: 0.

## Limitations

* AI-generated drafts were not treated as verified evidence.
* Numerical claims were checked against the local SQLite database.
* The V2 transcript is a prepared test record and not proof of an independently deployed assistant.
* No causal explanation for the cancellation increase was established.
* No December forecast or Bengaluru comparison was produced because the required data was unavailable.

## Responsible Use

AI assistance was used for drafting, explanation, query development, and documentation. Final project claims should be supported by the included data, SQL queries, and validation outputs.

\## Tools Used



| Tool | Purpose |

|---|---|

| ChatGPT (GPT-6) | Project planning, explanations, SQL drafting, assistant instructions, transcript drafting, and documentation support. |

| Python | Local data cleaning, calculations, and validation scripts. |

| SQLite | Running SQL queries and checking analytical results. |

| PowerShell | Running commands, managing project files, and checking outputs. |

| Git and GitHub | Version control and repository submission. |



\## Chat Log Summaries



\*These are retrospective summaries of the project conversations, not verbatim copies of prompts and replies.\*



\### Chat 1 — Data preparation and cleaning

\*\*Stage:\*\* Data preparation



ChatGPT helped explain the cleaning requirements, organize the cleaning workflow, and document the data-quality checks. The cleaning results were verified using local Python scripts and the SQLite database.



\### Chat 2 — SQL analysis and fact development

\*\*Stage:\*\* Analysis and fact sheet



ChatGPT helped draft and explain SQL queries, interpret cancellation patterns, and organize the evidence into a fact register. Query outputs were checked against the local database before being used in the project.



\### Chat 3 — Assistant design and testing

\*\*Stage:\*\* Assistant development and evaluation



ChatGPT helped draft assistant instructions, prepare test responses, identify unsupported claims, and organize the V0 and V2 audits. The V2 transcript is documented as a prepared test record, not an independently executed live test.



\## One AI Error Caught



An early AI-generated response reported the P2 website sign-up cancellation rate as 35%. The SQL result showed 86 cancellations out of 275 orders, or 31.27%. The incorrect figure was replaced with 31.3% in the corrected analysis.



