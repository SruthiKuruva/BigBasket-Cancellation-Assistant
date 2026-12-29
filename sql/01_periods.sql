
-- Compare cancellation performance across the two periods.

SELECT
    CASE
        WHEN order_date BETWEEN '2026-08-01' AND '2026-09-30'
            THEN 'Period 1: Aug-Sep'
        WHEN order_date BETWEEN '2026-10-01' AND '2026-11-30'
            THEN 'Period 2: Oct-Nov'
    END AS period,

    COUNT(*) AS total_orders,

    SUM(CASE WHEN status = 'cancelled' THEN 1 ELSE 0 END)
        AS cancelled_orders,

    ROUND(
        100.0 * SUM(CASE WHEN status = 'cancelled' THEN 1 ELSE 0 END)
        / COUNT(*), 2
    ) AS cancellation_rate_pct,

    SUM(CASE WHEN status = 'cancelled' THEN order_value ELSE 0 END)
        AS value_lost_inr,

    SUM(CASE WHEN status = 'delivered' THEN order_value ELSE 0 END)
        AS delivered_revenue_inr

FROM orders

WHERE order_date BETWEEN '2026-08-01' AND '2026-11-30'

GROUP BY period

ORDER BY period;
