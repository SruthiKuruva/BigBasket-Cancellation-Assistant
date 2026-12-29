# BigBasket Cancellation Assistant — Verified Fact Register

## Scope

All facts refer to the synthetic BigBasket Telangana and Andhra Pradesh dataset, covering 1 August 2026 to 30 November 2026. P1 = August–September 2026. P2 = October–November 2026. Unless otherwise stated, rates are rounded to one decimal place and averages to two decimal places. Store comparisons require at least 20 orders in the relevant period.

## 1. Verified facts

| ID | Statement | Scope | Source |
|---|---|---|---|
| F01 | The raw extract contains 1,621 order rows. | Entire raw dataset | Raw CSV audit |
| F02 | There are 21 duplicate extra rows; one row per repeated order ID was retained. | Entire raw dataset | Raw CSV audit; CLEANING.md |
| F03 | Thirteen rows were quarantined: 6 blank order values, 5 negative values, and 2 values above ₹100,000. | Entire raw dataset | Raw CSV audit; CLEANING.md |
| F04 | The cleaned dataset contains 1,587 orders. | Entire clean dataset | Cleaning validation; SQL01 |
| F05 | The cleaned dataset contains 1,425 delivered orders and 162 cancelled orders. | Entire clean dataset | SQL01; status control |
| F06 | The dataset contains 9 stores and 420 customers. | Dataset entities | Database validation |
| F07 | The clean order-date range is 1 August 2026 to 30 November 2026. | Entire clean dataset | SQL08 query 1 |
| F08 | P1 contains 700 orders, of which 41 were cancelled. | P1: Aug–Sep 2026 | SQL01 |
| F09 | P1 cancellation rate is 5.9%. | P1: Aug–Sep 2026 | SQL01; 41 / 700 |
| F10 | P1 cancelled order value is ₹34,250. | P1: Aug–Sep 2026 | SQL01 |
| F11 | P1 delivered revenue is ₹571,318. | P1: Aug–Sep 2026 | SQL01 |
| F12 | P2 contains 887 orders, of which 121 were cancelled. | P2: Oct–Nov 2026 | SQL01 |
| F13 | P2 cancellation rate is 13.6%. | P2: Oct–Nov 2026 | SQL01; 121 / 887 |
| F14 | P2 cancelled order value is ₹99,236. | P2: Oct–Nov 2026 | SQL01 |
| F15 | P2 delivered revenue is ₹678,491. | P2: Oct–Nov 2026 | SQL01 |
| F16 | The cancellation rate increased by 7.7 percentage points, calculated from the rounded rates: 13.6% − 5.9%. | P1 to P2 | SQL01; required reporting convention |
| F17 | The overall cancellation rate across the clean dataset is 10.2%. | Entire clean dataset | SQL01; 162 / 1,587 |
| F18 | Banjara Hills Hub had 140 P2 orders and 22 cancellations, a 15.7% cancellation rate. | P2 | SQL02 |
| F19 | Ameerpet Mart had 126 P2 orders and 10 cancellations, a 7.9% cancellation rate. | P2 | SQL02 |
| F20 | Gachibowli Hub had 95 P2 orders and 17 cancellations, a 17.9% cancellation rate. | P2 | SQL02 |
| F21 | Vijayawada Central had 125 P2 orders and 35 cancellations, a 28.0% cancellation rate. | P2 | SQL02 |
| F22 | Vijayawada Bypass had 87 P2 orders and 1 cancellation, a 1.1% cancellation rate. | P2 | SQL02 |
| F23 | Visakhapatnam MVP Colony had 115 P2 orders and 22 cancellations, a 19.1% cancellation rate. | P2 | SQL02 |
| F24 | Visakhapatnam Gajuwaka had 193 P2 orders and 11 cancellations, a 5.7% cancellation rate. | P2 | SQL02 |
| F25 | Guntur Brodipet had 6 P2 orders and 3 cancellations. Its 50.0% rate is below the 20-order reliability threshold and must not be ranked. | P2 | SQL02 |
| F26 | Warangal Hanamkonda had zero P2 orders; its cancellation rate is undefined, not zero. | P2 | SQL02 |
| F27 | The P2 company cancellation rate used for the store comparison is 13.6% when displayed to one decimal place. | P2 | SQL01; SQL05 |
| F28 | Four reliable stores were above the P2 company cancellation rate: Vijayawada Central, Visakhapatnam MVP Colony, Gachibowli Hub, and Banjara Hills Hub. | P2; at least 20 orders per store | SQL05 |
| F29 | The P1 store-level order counts were: Banjara Hills 90, Ameerpet 104, Gachibowli 88, Vijayawada Central 90, Vijayawada Bypass 85, MVP Colony 97, and Gajuwaka 146. Guntur Brodipet and Warangal Hanamkonda had zero orders. | P1 | SQL02 |
| F30 | Total unregistered orders were 54: 22 in P1 and 32 in P2. | P1 and P2 | SQL03 |
| F31 | App sign-up customers generated 786 orders: 334 in P1 and 452 in P2. | P1 and P2 | SQL03 |
| F32 | Referral sign-up customers generated 244 orders: 116 in P1 and 128 in P2. | P1 and P2 | SQL03 |
| F33 | Website sign-up customers generated 503 orders: 228 in P1 and 275 in P2. | P1 and P2 | SQL03 |
| F34 | The P2 website sign-up group had 86 cancellations from 275 orders, a 31.3% cancellation rate. | P2 | SQL03; 86 / 275 |
| F35 | The P2 app sign-up group had 28 cancellations from 452 orders, a 6.2% cancellation rate. | P2 | SQL03; 28 / 452 |
| F36 | The P2 referral sign-up group had 7 cancellations from 128 orders, a 5.5% cancellation rate. | P2 | SQL03; 7 / 128 |
| F37 | The P2 unregistered group had zero cancellations from 32 orders, a 0.0% cancellation rate. | P2 | SQL03; 0 / 32 |
| F38 | Dark Store website sign-up orders totalled 311: 143 in P1 and 168 in P2. | P1 and P2 | SQL04 |
| F39 | Retail Outlet website sign-up orders totalled 192: 85 in P1 and 107 in P2. | P1 and P2 | SQL04 |
| F40 | The P2 Dark Store website sign-up group had 80 cancellations from 168 orders, a 47.6% cancellation rate. | P2 | SQL04; 80 / 168 |
| F41 | The P2 Retail Outlet website sign-up group had 6 cancellations from 107 orders, a 5.6% cancellation rate. | P2 | SQL04; 6 / 107 |
| F42 | The P2 Dark Store website sign-up group's cancelled order value was ₹67,504. | P2 | SQL08 query 4 |
| F43 | The P2 Dark Store website sign-up group's cancelled order value was approximately 68.0% of all P2 cancelled order value. | P2 | SQL08 query 4; ₹67,504 / ₹99,236 |
| F44 | The P2 Dark Store website sign-up group contained 168 orders; the other P2 orders totalled 701. | P2 | SQL08 query 7 |
| F45 | Vijayawada Central's P2 website sign-up group had 62 orders and 31 cancellations, a 50.0% cancellation rate. | P2 | SQL08 query 6 |
| F46 | Vijayawada Central's other or unregistered P2 orders totalled 63, with 4 cancellations and a 6.3% cancellation rate. | P2 | SQL08 query 6 |
| F47 | The average number of website sign-up orders per reliable Dark Store was 35.75 in P1. | P1; four reliable Dark Stores | SQL08 query 5 |
| F48 | The average number of website sign-up orders per reliable Dark Store was 40.50 in P2. | P2; four reliable Dark Stores | SQL08 query 5 |
| F49 | Guntur Brodipet opened on 26 October 2026 and had 6 P2 orders. | P2 | SQL08 query 8 |
| F50 | Warangal Hanamkonda opened on 20 November 2026 and had zero P2 orders. | P2 | SQL08 query 8 |
| F51 | There were 47 customers who never placed an order, as identified using NOT EXISTS. | Customer table compared with orders | SQL06 |
| F52 | NOT IN returned 0 for the never-ordered customer check because the orders customer_id data includes NULL values. | Customer table compared with orders | SQL06 |
| F53 | Average delivered spending per registered customer with at least one delivered order was ₹3,149.15. | Entire clean dataset | SQL07 |
| F54 | 159 registered customers had delivered spending above the average of ₹3,149.15. | Entire clean dataset | SQL07 |
| F55 | Mean order value was ₹871.64. | All clean orders | CLEANING.md; validation |
| F56 | Median order value was ₹596.00. | All clean orders | CLEANING.md; validation |
| F57 | Total delivered revenue was ₹1,249,809. | Entire clean dataset | SQL01; period totals |
| F58 | Total cancelled order value was ₹133,486. | Entire clean dataset | SQL01; period totals |
| F59 | There were 563 missing customer ratings in the clean dataset. | Entire clean dataset | SQL08 query 3 |
| F60 | No cancelled order had a delivery date. | Entire clean dataset | SQL08 query 2 |
| F61 | Mean rating among rated delivered orders was 3.72 from 466 rated delivered orders in P1. | P1 | SQL08 query 9 |
| F62 | Mean rating among rated delivered orders was 3.77 from 558 rated delivered orders in P2. | P2 | SQL08 query 9 |

## 2. Reconciliation checks

| Check | Calculation | Expected | Difference |
|---|---|---:|---:|
| Raw rows to clean rows | 1,621 − 21 duplicates − 13 quarantined | 1,587 | 0 |
| Period order totals | 700 + 887 | 1,587 | 0 |
| Delivered orders | 659 + 766 | 1,425 | 0 |
| Cancelled orders | 41 + 121 | 162 | 0 |
| P1 cancelled value | P1 cancelled order value | ₹34,250 | ₹0 |
| P2 cancelled value | P2 cancelled order value | ₹99,236 | ₹0 |
| Total cancelled value | ₹34,250 + ₹99,236 | ₹133,486 | ₹0 |
| P1 delivered revenue | P1 delivered revenue | ₹571,318 | ₹0 |
| P2 delivered revenue | P2 delivered revenue | ₹678,491 | ₹0 |
| Total delivered revenue | ₹571,318 + ₹678,491 | ₹1,249,809 | ₹0 |

All listed reconciliation differences are zero.

## 3. Questions the dataset cannot answer

| Question type | Response | Missing field or evidence |
|---|---|---|
| Why did cancellations increase? | CANNOT TELL | Direct evidence of the cause; the dataset shows patterns, not causation |
| Did the Vijayawada Central manager cause the increase? | HUMAN REVIEW | Dispatch records, staffing records, manager actions, and investigation evidence |
| Were orders cancelled because of late delivery? | CANNOT TELL | Promised delivery time, actual dispatch time, delivery attempt time, and cancellation reason |
| Did customers react to a particular marketing offer? | CANNOT TELL | Offer exposure, campaign IDs, offer redemption, and customer-level campaign history |
| Which website page or signup step caused cancellations? | CANNOT TELL | Website journey, session, conversion, and signup funnel data |
| Were customers dissatisfied with product quality? | CANNOT TELL | Cancellation reasons, complaints, product-level issues, and customer feedback |
| What will the cancellation rate be next month? | CANNOT TELL | Future observations and a validated forecasting method |
| What was the cancellation rate for the full year? | CANNOT TELL | Orders outside the August–November 2026 reporting period |
| Is Guntur Brodipet truly the worst-performing store? | CANNOT TELL | A sufficient number of orders; it has only 6 P2 orders |
| What was Warangal Hanamkonda's cancellation rate? | CANNOT TELL | It had zero P2 orders, so the rate is undefined |
| Did customers place orders through the same channel they used to sign up? | CANNOT TELL | Actual order-placement channel; sign-up channel is not the same field |
| Did cancellations result in a confirmed financial loss? | CANNOT TELL | Refunds, recovered inventory, replacement orders, contribution margin, and actual financial impact |

## 4. Rules for using this fact register

1. Use the stated period and scope for every fact.
2. Report cancellation rates to one decimal place and averages to two decimal places.
3. Calculate the reported change from the rounded period rates: 13.6% − 5.9% = 7.7 percentage points.
4. Apply the minimum 20-order threshold before comparing or ranking stores within a period.
5. Do not rank stores with fewer than 20 orders.
6. Treat a zero-order store's cancellation rate as undefined, not 0%.
7. Treat sign-up channel as a customer attribute, not proof of the channel used to place an order.
8. Call cancelled order value “cancelled order value”; do not call it confirmed financial loss.
9. Describe relationships as associations, not causes.
10. Do not blame a manager, employee, team, or customer without supporting evidence.
11. Use CANNOT TELL when the required field or evidence is absent.
12. Use HUMAN REVIEW when an allegation or operational decision requires investigation.
13. Do not extrapolate these four months into a full-year result or forecast.
