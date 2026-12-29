# Problem Framing

## Business Context

BigBasket operates nine stores across Telangana and Andhra Pradesh. The available dataset covers orders from August to November 2026.

The business has observed an increase in cancellations between the two reporting periods.

## Business Problem

The cancellation rate increased between:

* P1: August–September 2026
* P2: October–November 2026

The objective is to identify where cancellations increased, examine patterns across stores and signup channels, and provide evidence-based findings.

## Key Questions

1. How did the cancellation rate change between P1 and P2?
2. Which stores had high cancellation rates?
3. Which signup channels were associated with cancellations?
4. Did store type and signup channel show different cancellation patterns?
5. Which stores performed worse than the company-wide P2 rate?
6. How many customers have never placed an order?
7. Which registered customers had high delivered spending?
8. What additional patterns can be identified from the available data?

## Scope

* Geography: Telangana and Andhra Pradesh stores in the supplied dataset.
* Period: August–November 2026.
* P1: August–September 2026.
* P2: October–November 2026.
* Analysis: order cancellations, stores, signup channels, store types and customer spending.

## Reliability Rules

* Use cleaned data for analysis.
* Apply a minimum of 20 orders before ranking a store by cancellation rate.
* Treat stores with no orders as having an undefined cancellation rate, not zero.
* Distinguish cancelled order value from confirmed financial loss.
* Do not infer causes from correlations or associations.
* Do not assign blame to individual employees without supporting evidence.

## Data Limitations

The dataset does not establish:

* Full-year 2026 cancellation performance.
* The actual causes of cancellations.
* Delivery delays or dispatch performance.
* Individual manager or employee responsibility.
* Performance outside the supplied geography and period.

## Expected Outcome

\## Hypotheses and Tests



The following hypotheses are examined using the cleaned dataset. A hypothesis is not treated as true unless the available evidence supports it.



| No. | Hypothesis | Columns / data required | Test |

|---|---|---|---|

| H1 | The cancellation rate increased in P2 compared with P1. | `order\_date`, `status`, `order\_id` | Calculate cancellation rates separately for P1 and P2 and compare them. |

| H2 | Vijayawada Central had an unusually high cancellation rate in P2. | `store\_code`, `store\_name`, `order\_date`, `status` | Calculate its P2 cancellation rate and compare it with the company-wide P2 rate, applying the 20-order reliability threshold. |

| H3 | Website sign-up customers had a higher cancellation rate than app and referral sign-up customers in P2. | `customer\_id`, `sign\_up\_channel`, `order\_date`, `status` | Group P2 orders by customer sign-up channel and compare cancellation rates. |

| H4 | Dark Stores had a different cancellation pattern from Retail Outlets. | `store\_type`, `sign\_up\_channel`, `order\_date`, `status` | Compare cancellation counts and rates by store type and sign-up channel for each period. |

| H5 | Guntur Brodipet was one of the worst-performing stores in P2. | `store\_name`, `order\_date`, `status`, `order\_id` | Calculate its P2 order count and cancellation rate, then check whether it meets the minimum 20-order threshold. |



\### Untestable Hypothesis



\*\*Hypothesis:\*\* Vijayawada Central's manager caused the increase in cancellations through poor dispatch management.



\*\*Why it cannot be tested:\*\* The dataset contains no dispatch timestamps, delivery-delay records, operational incident reports, or evidence linking individual managers to cancellation decisions. Store-level cancellation patterns cannot establish individual responsibility.



\### Interpretation



These tests identify patterns and associations, not causes. A high cancellation rate does not by itself prove poor management, customer behaviour, or operational failure. Stores below the 20-order threshold must not be ranked as reliable comparisons.



Produce reproducible SQL analysis, a documented evidence base, an assistant that handles uncertainty responsibly, and a business memo with practical recommendations supported by the data.

