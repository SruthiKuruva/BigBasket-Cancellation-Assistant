# Decisions and Assumptions



## Assumptions and decisions



This document records the assumptions, analytical choices, rejected alternatives, and reasons used in the BigBasket cancellation analysis.



### 1. Reporting periods



- P1 is 1 August to 30 September 2026.

- P2 is 1 October to 30 November 2026.

- The `order_date` field determines the reporting period.

- Only the supplied August–November 2026 data is included.



**Rejected alternative:** Treating the results as full-year 2026 performance.



**Reason:** The dataset covers only four months. A full-year conclusion would be unsupported.



### 2. Duplicate and invalid records



- Duplicate `order_id` records are reduced to one record by keeping the first occurrence.

- Orders with blank, negative, or greater-than-100,000 order values are quarantined.

- Order values are converted to numeric values after removing currency symbols and commas.

- Ratings outside the 1–5 range are treated as missing.



**Rejected alternative:** Keeping invalid order values or silently replacing them with zero.



**Reason:** These values could distort averages, totals, and business conclusions. Quarantine preserves the records for review without including them in the clean analysis.



### 3. Status and city standardization



- Status values are trimmed and standardized.

- Different spellings of cancelled, including `Canceled`, are standardized to `cancelled`.

- City labels are standardized to consistent city names. For example, `Hyd` and `Hyderbad` map to Hyderabad, while `Vizag` maps to Visakhapatnam.



**Rejected alternative:** Treating capitalization and spelling variations as separate categories.



**Reason:** This would split the same city or status into multiple groups and produce misleading totals.



### 4. Store reliability threshold



- A store must have at least 20 orders in the relevant period to qualify for cancellation-rate ranking.

- Stores below 20 orders are shown for transparency but are not treated as reliable comparisons.

- A store with zero orders has an undefined cancellation rate.



**Rejected alternative:** Ranking every store by cancellation percentage, regardless of order volume.



**Reason:** A small number of orders can produce an extreme percentage that is not a dependable performance comparison.



**Application:** Guntur Brodipet had only 6 P2 orders and is below the reliability threshold. Warangal Hanamkonda had zero orders, so its cancellation rate is undefined.



### 5. Cancellation and financial measures



- Cancellation rate = cancelled orders divided by all clean orders, multiplied by 100.

- Cancellation-rate change is calculated as the difference between the rounded P2 and P1 rates.

- Cancelled order value is the sum of order values for cancelled orders.

- Delivered revenue includes only delivered orders.



**Rejected alternative:** Describing cancelled order value as confirmed financial loss.



**Reason:** The dataset does not establish refunds, recovered payments, replacement orders, or actual financial impact.



### 6. Customer sign-up channels



- The channel field represents the customer's sign-up channel, not necessarily the channel used to place an order.

- Orders without a registered customer ID are classified as `Unregistered`.

- Unregistered orders are reported separately and are not ranked as a customer sign-up channel.



**Rejected alternative:** Calling website sign-up orders website-placed orders.



**Reason:** The dataset does not contain a verified order-placement channel.



### 7. Dark Store website group



- A Dark Store website order is defined as an order from a Dark Store whose customer has the website sign-up channel.

- Dark Store and website sign-up are combined only for the specifically defined analysis.

- The resulting pattern is treated as an association, not proof of causation.



**Rejected alternative:** Assuming that website sign-up or Dark Store operations caused cancellations.



**Reason:** The dataset does not establish why an order was cancelled.



### 8. Never-ordered customers



- `NOT IN` returned 0 because the orders subquery contained NULL customer IDs.

- `NOT EXISTS` returned 47 customers who had never placed an order.

- The `NOT EXISTS` result is used as the correct count.



**Rejected alternative:** Using the `NOT IN` result without handling NULL values.



**Reason:** NULL values can change the behavior of a `NOT IN` comparison and produce an incorrect result.



### 9. High-spending customers



- High-spending customers are registered customers whose total delivered spending is above the average total delivered spending per registered customer with at least one delivered order.

- Cancelled orders are excluded.

- Unregistered orders are excluded because they cannot be attributed to a registered customer.



**Results:**

- Average delivered spending: INR 3,149.15.

- Customers above this average: 159.



**Rejected alternative:** Including cancelled orders or treating each order as a separate customer spending observation.



**Reason:** The analysis measures customer-level delivered spending, not order-level spending.



## Important analytical findings



- P1 cancellation rate: 5.9%.

- P2 cancellation rate: 13.6%.

- Increase: 7.7 percentage points.

- Vijayawada Central increased from 4.44% in P1 to 28.00% in P2.

- Vijayawada Bypass remained nearly unchanged, from 1.18% to 1.15%.

- Four reliable P2 stores were above the company cancellation rate.

- Website sign-up customers had 86 cancellations among 275 P2 orders.

- The Dark Store website-signup group had 80 cancellations among 168 P2 orders.

- The 47 never-ordered customer result uses `NOT EXISTS`.



## Interpretation limits



These results describe patterns in the supplied dataset. They do not prove that a particular manager, employee, customer group, marketing campaign, or store operation caused the increase.



The dataset does not contain sufficient evidence to establish dispatch delays, individual responsibility, full-year performance, or future cancellation rates.



All business conclusions should be checked against the supporting SQL outputs and fact register before operational action is taken.
