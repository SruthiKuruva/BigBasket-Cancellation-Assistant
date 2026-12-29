# Business Memo: BigBasket Cancellation Analysis

**To:** Sridevi Gadde  
**From:** Data Analyst – Capstone Project  
**Subject:** Investigation of Order Cancellation Increase in Telangana and Andhra Pradesh  
**Period analysed:** August–November 2026

## 1. Executive Summary

The analysis of BigBasket's synthetic order data shows a substantial increase in cancellations between August–September and October–November 2026.

The cancellation rate increased from **5.86% to 13.64%**, a rise of **7.78 percentage points**.

The analysis identifies specific stores and customer sign-up groups that deserve further investigation. However, the available data does not establish the actual causes of cancellations or prove individual employee responsibility.

## 2. Key Findings

### Overall cancellation trend

| Metric | Aug–Sep | Oct–Nov |
|---|---:|---:|
| Total orders | 700 | 887 |
| Cancelled orders | 41 | 121 |
| Cancellation rate | 5.86% | 13.64% |
| Cancelled order value | ₹34,250 | ₹99,236 |

The increase in cancellations requires further operational investigation.

### Sign-up channel analysis

The website sign-up group recorded the highest Period 2 cancellation rate:

- Website: 86 cancellations out of 275 orders (31.27%).
- App: 28 out of 452 (6.19%).
- Referral: 7 out of 128 (5.47%).
- Unregistered: 0 out of 32 (0%).

These figures refer to customer sign-up channels, not necessarily the channels used to place individual orders.

### Store-level findings

Four reliable stores had Period 2 cancellation rates above the cluster rate of 13.64%:

| Store | Cancellation rate |
|---|---:|
| Vijayawada Central | 28.00% |
| Visakhapatnam MVP Colony | 19.13% |
| Gachibowli Hub | 17.89% |
| Banjara Hills Hub | 15.71% |

Vijayawada Central has the highest rate among these reliable stores and should be prioritised for investigation.

### Dark Store and website sign-up group

The Dark Store + Website sign-up group recorded:

- 168 orders.
- 80 cancellations.
- ₹67,504 in cancelled order value.

This represents approximately 68.02% of the total Period 2 cancelled order value of ₹99,236.

This is an observed association, not proof that the store type or sign-up channel caused the cancellations.

## 3. Recommendations

1. **Investigate Vijayawada Central:** Review dispatch records, staffing, order handling, inventory availability and cancellation logs.
2. **Investigate Dark Store website sign-ups:** Examine the 80 cancelled orders to identify common patterns and operational issues.
3. **Review cancellation reasons:** Collect structured cancellation reasons from customers and operational teams.
4. **Monitor store performance:** Track cancellation rates regularly, using the minimum 20-order threshold for store comparisons.
5. **Improve data collection:** Record timestamps, delivery delays, cancellation reasons and order-handling events to support root-cause analysis.

## 4. Limitations

- The dataset covers August–November 2026 only.
- December and full-year cancellation rates cannot be calculated.
- No Bengaluru comparison data is available.
- The available data does not establish why customers cancelled orders.
- The analysis cannot establish whether a particular manager or employee caused the increase.

## 5. Conclusion

The cancellation rate increased significantly in October–November 2026. Vijayawada Central and the Dark Store + Website sign-up group are important areas for further investigation.

Management should use these findings to guide evidence collection and operational reviews rather than assigning blame without supporting evidence.

The next step should be a focused investigation of cancellation reasons and order-level operational records.