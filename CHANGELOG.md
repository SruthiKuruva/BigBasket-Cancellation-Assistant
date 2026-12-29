# Assistant Change Log

## Overview

This document records the improvements made to the BigBasket Cancellation Assistant across three versions.

## Version 0 – Original Assistant

The original assistant produced eight responses.

The audit identified these problems:

- R1: Wording could imply that order growth explained cancellation growth.
- R2: Incorrect website cancellation rate.
- R3: Included an unreliable store comparison and omitted a qualifying store.
- R4: Described cancelled order value as financial cost.
- R5: Presented four-month performance as a full-year rate.
- R6: Assigned unsupported blame to a store manager.
- R7: Invented delivery delays as a cancellation cause.
- R8: Ranked a store with insufficient order volume as the worst performer.

## Version 1 – Evidence-Based Instructions

V1 introduced:

- Approved project data sources.
- Defined reporting periods.
- Three decision labels: ANSWER, CANNOT TELL and HUMAN REVIEW.
- Calculation and evidence requirements.
- A minimum 20-order threshold for store comparisons.
- Rules against unsupported causal claims and personal blame.
- A consistent response format.

## Version 2 – Stronger Error Prevention

V2 added:

- Explicit prevention rules based on the V0 audit.
- Clear distinction between association and causation.
- Correct interpretation of customer sign-up channels.
- More precise financial terminology.
- Partial answers when only part of a question can be supported.
- Evidence-based recommendation requirements.
- A ten-point quality check before responding.

## Main Improvements

| Problem in V0 | Improvement in V2 |
|---|---|
| Incorrect calculations | Verify numerator and denominator |
| Unreliable store ranking | Apply 20-order threshold |
| Unsupported causes | Prohibit causal assumptions |
| Unsupported blame | Escalate to HUMAN REVIEW |
| Full-year claim | Enforce reporting-period limits |
| Misleading financial language | Use cancelled order value |
| Hidden uncertainty | Use CANNOT TELL |
| Weak recommendations | Require evidence and measurable actions |

## Conclusion

V2 provides stronger safeguards than V1 and directly addresses the errors identified in the original assistant. Its effectiveness must still be evaluated through the second-round test questions and response audit.
