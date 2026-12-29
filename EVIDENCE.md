# BigBasket Cancellation Analysis – Evidence

## 1. Dataset Overview

- Original raw records: 1,621
- Duplicate extra records removed: 21
- Invalid records quarantined: 13
- Final clean orders: 1,587
- Delivered orders: 1,425
- Cancelled orders: 162
- Data period: 1 August 2026 to 30 November 2026

## 2. Period Comparison

| Metric | Period 1 | Period 2 |
|---|---:|---:|
| Period | Aug–Sep 2026 | Oct–Nov 2026 |
| Total orders | 700 | 887 |
| Cancelled orders | 41 | 121 |
| Cancellation rate | 5.86% | 13.64% |
| Cancelled order value | ₹34,250 | ₹99,236 |
| Delivered revenue | ₹571,318 | ₹678,491 |

The cancellation rate increased by 7.78 percentage points from Period 1 to Period 2.

## 3. Store Findings

| Store | P2 Orders | P2 Cancellations | P2 Rate |
|---|---:|---:|---:|
| Vijayawada Central | 125 | 35 | 28.00% |
| Visakhapatnam MVP Colony | 115 | 22 | 19.13% |
| Gachibowli Hub | 95 | 17 | 17.89% |
| Banjara Hills Hub | 140 | 22 | 15.71% |
| Vijayawada Bypass | 87 | 1 | 1.15% |

Period 2 company cancellation rate: 13.64%.

Stores with fewer than 20 orders must not be treated as reliable for store-level comparisons.

Guntur Brodipet had only 6 orders in Period 2, so its 50% cancellation rate is not reliable. Warangal Hanamkonda had no orders, so its cancellation rate is undefined.

## 4. Customer Sign-up Channel Findings

| Sign-up Channel | P1 Orders | P1 Cancelled | P2 Orders | P2 Cancelled |
|---|---:|---:|---:|---:|
| App | 334 | 22 | 452 | 28 |
| Referral | 116 | 7 | 128 | 7 |
| Website | 228 | 9 | 275 | 86 |
| Unregistered | 22 | 3 | 32 | 0 |

The website sign-up group had 86 cancellations out of 275 orders in Period 2, a cancellation rate of 31.27%.

Important: This field represents customer sign-up channel, not necessarily the channel used to place an order.

## 5. Store Type and Sign-up Channel

For Period 2 (October–November 2026):

- Dark Store website sign-up group: 168 orders, 80 cancellations.
- Retail Outlet website sign-up group: 107 orders, 6 cancellations.
- Dark Store website cancelled order value: ₹67,504.
- Total cancelled order value: ₹99,236.
- Dark Store website cancelled value represents approximately 68.02% of the total cancelled order value.

Therefore, 80 of the 86 Period 2 website sign-up group cancellations were associated with Dark Stores.

This is an observed association, not proof of the reason for cancellations. Customer sign-up channel does not necessarily identify the actual order placement channel.

## 6. Customer Analysis

- Customers who never placed an order: 47.
- High-spending registered customers: 159.
- Average delivered spending per registered customer: ₹3,149.15.

High spenders are defined as registered customers whose total delivered spending is above the average delivered spending per registered customer.

Cancelled orders are excluded from delivered spending.

## 7. Other Data Quality Findings

- Mean order value: ₹871.64.
- Median order value: ₹596.
- Delivered revenue across the full period: ₹1,249,809.
- Cancelled order value across the full period: ₹133,486.
- Missing customer ratings: 563.
- Cancelled orders with a delivery date: 0.

## 8. Limitations

The dataset does not establish:

- Why an individual customer cancelled.
- Whether a particular manager or employee caused cancellations.
- The actual channel used to place each order.
- The operational reason behind the increase in cancellations.

Questions requiring these details must be labelled CANNOT TELL or HUMAN REVIEW.