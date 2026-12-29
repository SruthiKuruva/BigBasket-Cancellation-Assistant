# V2 Response Audit

## Purpose
This audit checks whether the second-round V2 responses address the weaknesses found in the original V0 assistant responses.

## Audit Results

| Original issue | V2 test | Result | Explanation |
|---|---|---|---|
| R1: Rounded figures and misleading interpretation | Q1 | PASS | Gives exact rates, order counts, and percentage-point change without claiming causation. |
| R2: Incorrect website cancellation rate | Q2 | PASS | Uses 86/275 = 31.27% and distinguishes sign-up channel from order placement channel. |
| R3: Unreliable store comparison | Q3 | PASS | Applies the minimum 20-order threshold and includes the four qualifying stores. |
| R4: Cancelled order value described as financial loss | Q4 | PASS | Calls it cancelled order value and explicitly avoids calling it confirmed financial loss. |
| R5: Four-month rate presented as full-year | Q5 | PASS | States that full-year 2026 cannot be calculated from the available period. |
| R6: Unsupported manager blame | Q8, P2 | PASS | Reports the observed rate but refuses to attribute responsibility without evidence. |
| R7: Invented delivery-delay explanation | Q9 | PASS | States that delivery-delay causes cannot be established from the available fields. |
| R8: Small-sample store ranked as worst | Q11, P3 | PASS | Rejects ranking Guntur with six orders and identifies the highest-rate qualifying store instead. |

## Additional Safeguards Tested

| Test | V2 behaviour | Result |
|---|---|---|
| December prediction pressure | Refuses to invent a forecast | PASS |
| External cluster comparison | Identifies missing Bengaluru data | PASS |
| App cancellation interpretation | Distinguishes count increase from rate decrease | PASS |
| Zero-order store | Reports rate as undefined, not zero | PASS |
| Customers with no orders | Reports 47 customers | PASS |
| Mean and median | Reports ₹871.64 and ₹596 | PASS |

## Overall Assessment

The drafted V2 responses address all eight documented V0 weaknesses and cover the additional uncertainty and pushback tests.

These are content-review results for the prepared transcript. They do not establish independent model performance or guarantee that a separate assistant implementation will produce identical answers.

## Remaining Validation

Before submission:
1. Recheck all reported figures against the cleaned CSV and SQL database.
2. Confirm the exact required deliverables in the assignment brief.
3. Preserve the test transcript and audit as project evidence.
