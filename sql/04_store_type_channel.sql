SELECT
    s.store_type,

    CASE
        WHEN o.customer_id IS NULL THEN 'Unregistered'
        ELSE COALESCE(c.sign_up_channel, 'Unknown')
    END AS channel,

    COUNT(*) AS total_orders,

    SUM(CASE WHEN o.order_date BETWEEN '2026-08-01' AND '2026-09-30'
             THEN 1 ELSE 0 END) AS p1_orders,

    SUM(CASE WHEN o.order_date BETWEEN '2026-08-01' AND '2026-09-30'
              AND o.status = 'cancelled'
             THEN 1 ELSE 0 END) AS p1_cancelled,

    SUM(CASE WHEN o.order_date BETWEEN '2026-10-01' AND '2026-11-30'
             THEN 1 ELSE 0 END) AS p2_orders,

    SUM(CASE WHEN o.order_date BETWEEN '2026-10-01' AND '2026-11-30'
              AND o.status = 'cancelled'
             THEN 1 ELSE 0 END) AS p2_cancelled

FROM orders o
JOIN stores s
    ON o.store_code = s.store_code
LEFT JOIN customers c
    ON o.customer_id = c.customer_id

GROUP BY s.store_type, channel
ORDER BY s.store_type, channel;