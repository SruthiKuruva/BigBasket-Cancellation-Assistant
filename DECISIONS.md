## Store analysis decisions

- Stores with fewer than 20 orders in a period are classified as below the reliability threshold.
- Guntur Brodipet is not treated as reliable because it has only 6 Period 2 orders.
- Warangal Hanamkonda has no orders in either period; its cancellation rate is undefined.
- Vijayawada Central's cancellation rate increased from 4.44% to 28.00%.
- Vijayawada Bypass remained almost unchanged, from 1.18% to 1.15%.
- These results identify a store-level pattern but do not establish manager responsibility or causation.
## Channel analysis decisions

- Channel order totals reconcile to 700 orders in Period 1 and 887 orders in Period 2.
- Website signup-channel cancellations increased from 9 to 86.
- App signup-channel cancellations increased from 22 to 28.
- Referral signup-channel cancellations remained at 7.
- Unregistered orders are retained as a separate group and are not ranked as a customer channel.
- The channel field represents customer signup channel, not necessarily the channel used to place an order.
- These results show an association, not proof that marketing or customer behaviour caused cancellations.
## Store type and channel analysis decisions

- Store type totals reconcile to 700 Period 1 orders and 887 Period 2 orders.
- Dark Store website-signup group cancellations increased from 8 to 80.
- Retail Outlet website-signup group cancellations increased from 1 to 6.
- Dark Stores account for 80 of the 86 Period 2 website-signup group cancellations.
- This is a descriptive association and does not establish the cause of cancellations.
## Store versus company analysis decisions

- Period 2 company cancellation rate is 13.64%.
- Four reliable stores are above the company rate:
  - Vijayawada Central: 28.00%.
  - Visakhapatnam MVP Colony: 19.13%.
  - Gachibowli Hub: 17.89%.
  - Banjara Hills Hub: 15.71%.
- Vijayawada Central has the highest Period 2 cancellation rate among these stores.
- Other stores are also above the company rate, so the issue is not exclusive to Vijayawada Central.
- Store-level rates do not establish individual manager responsibility.
## Never-ordered customer analysis decisions

- NOT IN returned 0 customers because the orders subquery contains NULL customer IDs.
- NOT EXISTS returned 47 customers who have never placed an order.
- The NOT EXISTS result is used as the correct count.
- NULL values must be considered when writing SQL subqueries.
## High-spending customer analysis decisions

- High-spending customers are defined as registered customers whose total delivered spending is above the average total delivered spending per registered customer.
- The SQL table-subquery method identifies 159 customers above this average.
- Cancelled orders are excluded from spending calculations.
- Unregistered orders are excluded because they cannot be attributed to a registered customer.
## High-spending customer results

- Average delivered spending per registered customer: ₹3,149.15.
- Number of customers spending above this average: 159.
- Only delivered orders are included.
- Cancelled orders and unregistered customers are excluded.