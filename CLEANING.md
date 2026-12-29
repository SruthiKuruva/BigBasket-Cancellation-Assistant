
# Data Cleaning Report

## 1. Dataset overview

The original synthetic BigBasket dataset contains 1,621 raw rows.
The dataset covers orders from 1 August 2026 to 30 November 2026.

The generated database contains 9 stores and 420 customers.

## 2. Data quality issue log

| Issue | Count | Treatment |
|---|---:|---|
| Duplicate extra order IDs | 21 | Removed duplicate rows |
| Blank order values | 6 | Quarantined |
| Negative order values | 5 | Quarantined |
| Unusually high order values | 2 | Quarantined |
| Invalid ratings (0 or 6) | 9 | Converted to missing |
| City spelling variations | Multiple | Standardized |
| Status spelling variations | Multiple | Standardized |
| Blank customer IDs | 54 clean orders | Preserved as unregistered |

## 3. Cleaning rules and formulas

1. Duplicate removal:
   Keep the first occurrence of each order_id.
   Formula: Duplicate extra rows = Raw rows - Unique order IDs.

2. Order value:
   Remove the rupee symbol and commas before numeric conversion.
   Formula: Clean order value = Numeric value after removing formatting.

3. Quarantine:
   Quarantine blank, negative and unusually high order values.
   Formula: Quarantined rows = 6 + 5 + 2 = 13.

4. City standardization:
   Hyderabad, Hyd and Hyderbad are mapped to Hyderabad.
   Vijayawada spelling variants are mapped to Vijayawada.
   Vizag and Visakhapatnam variants are mapped to Visakhapatnam.
   Guntur and Warangal variants are standardized.

5. Status standardization:
   Delivered variations become delivered.
   Cancelled, Canceled and capitalization variations become cancelled.

6. Rating validation:
   Ratings must be between 1 and 5.
   Invalid ratings are converted to missing values; orders are retained.

7. Customer IDs:
   Blank customer IDs are retained and treated as unregistered orders.

## 4. Before and after validation

| Validation | Before cleaning | After cleaning |
|---|---:|---:|
| Raw data rows | 1,621 | 1,587 |
| Unique order IDs | 1,600 | 1,587 |
| Numeric order values after parsing | 1,615 | 1,587 |
| Nonblank order values (COUNTA) | 1,615 | 1,587 |
| Negative order values | 5 | 0 |
| Blank order values | 6 | 0 |
| Unusually high values | 2 | 0 |
| Duplicate extra rows | 21 | 0 |
| Invalid ratings | 9 | 0 |

Note: COUNT refers to numeric order values after parsing the raw currency-formatted text. COUNTA refers to nonblank order-value cells.

## 5. Reconciliation

Raw rows = 1,621

Duplicate extra rows removed = 21

Quarantined rows = 13

Clean rows = 1,587

Reconciliation formula:

1,621 - 21 - 13 = 1,587

Difference = 0.

## 6. Control totals

| Measure | Result |
|---|---:|
| Total clean orders | 1,587 |
| Delivered orders | 1,425 |
| Cancelled orders | 162 |
| Cancellation rate | 10.21% |
| Delivered revenue | ₹12,49,809 |
| Mean order value | ₹871.64 |
| Median order value | ₹596 |

Formula:

Cancellation rate = (Cancelled orders / Total orders) × 100

= (162 / 1,587) × 100 = 10.21%

Mean order value = Sum of clean order values / Number of clean orders.

Median order value = Middle value after sorting all clean order values.

Delivered revenue = Sum of order values for delivered orders.

## 7. City-wise status summary

| City | Delivered | Cancelled |
|---|---:|---:|
| Hyderabad | 575 | 68 |
| Vijayawada | 346 | 41 |
| Visakhapatnam | 501 | 50 |
| Guntur | 3 | 3 |
| Warangal | 0 | 0 |

Warangal has no orders. Its cancellation rate is undefined, not zero.

## 8. Limitations

- The data is synthetic, not actual BigBasket operational data.
- Cancelled orders have no delivery dates.
- Missing customer IDs prevent channel attribution for some orders.
- Small store samples should not be used for reliable store rankings.
- The dataset only covers August to November 2026.
