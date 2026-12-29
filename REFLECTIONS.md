# Capstone Reflection Answers



## 1\. Which fact sheet number do you trust least, and why?



I trust F55 (mean order value of INR 871.64) least as a standalone business indicator. The mean can be influenced by unusually high order values and is higher than the median of INR 596. The calculation may be correct, but the mean alone does not show the distribution of order values. I would examine the median and full distribution before using it to make operational decisions.

## 2\. What would rules without gates get wrong?



Rules without validation gates could still produce unsupported answers. For example, an assistant might follow the 20-order store threshold incorrectly, use an unreconciled total, or report cancelled order value as confirmed financial loss. Gates check the input, reconciliation, output, and need for human review before an answer is accepted.



## 3\. What would you add to the fact sheet?



I would add structured cancellation reasons, order dispatch timestamps, promised and actual delivery times, inventory availability at order time, and order-handling event records. These fields would help investigate whether cancellations are associated with stock problems, dispatch delays, or other operational issues. They would support better investigation but would not automatically prove causation.

