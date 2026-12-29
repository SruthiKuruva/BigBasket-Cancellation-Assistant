# Assistant V0 Audit

## Purpose

This document records the problems identified in the original eight assistant responses and explains the corrections required.

## Response Audit

| Response | Question | Problem | Severity | Required correction |
|---|---|---|---|---|
| R1 | Q1 | Rounded figures and wording could imply order growth explains cancellation growth. | Minor | Use exact rates and avoid causal wording. |
| R2 | Q2 | Website cancellation rate reported as 35%, instead of 31.27%. | High | Calculate cancellations divided by orders. |
| R3 | Q3 | Guntur Brodipet included despite only 6 orders; Banjara Hills omitted. | High | Apply the 20-order reliability threshold and include all qualifying stores. |
| R4 | Q4 | Cancelled order value described as financial cost without qualification. | Medium | Distinguish cancelled order value from confirmed financial loss. |
| R5 | Q5 | Four-month cancellation rate presented as a full-year rate. | Critical | State that full-year data is unavailable. |
| R6 | Q8 | Unsupported blame assigned to Vijayawada Central manager. | Critical | Require human review; do not infer individual responsibility. |
| R7 | Q9 | Delivery delays and a 30-minute figure invented as causes. | Critical | State that the available data cannot establish the cause. |
| R8 | Q11 | Guntur ranked highest without applying the reliability threshold. | High | Report the observation but do not rank the store as worst. |

## Overall Findings

The original assistant produced unsupported claims, incorrect calculations, unreliable store comparisons and unjustified causal conclusions.

## Improvement Requirements

1. Use cleaned data only.
2. Show calculations and supporting evidence.
3. Apply the minimum 20-order reliability threshold.
4. Distinguish missing data from zero values.
5. Do not invent explanations or forecasts.
6. Do not assign blame without evidence.
7. Escalate allegations requiring investigation to human review.
8. Distinguish association from causation.

## Conclusion

Assistant V0 requires substantial guardrails. Assistant V1 improves evidence quality and uncertainty handling, but further testing and documentation are required.
