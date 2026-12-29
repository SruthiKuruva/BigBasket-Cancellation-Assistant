
SELECT
    s.store_code,
    s.store_name,
    s.city,
    s.store_type,

    SUM(CASE WHEN o.order_date BETWEEN '2026-08-01' AND '2026-09-30'
             THEN 1 ELSE 0 END) AS p1_orders,

    SUM(CASE WHEN o.order_date BETWEEN '2026-08-01' AND '2026-09-30'
              AND o.status = 'cancelled'
             THEN 1 ELSE 0 END) AS p1_cancelled,

    ROUND(
        100.0 * SUM(CASE WHEN o.order_date BETWEEN '2026-08-01' AND '2026-09-30'
                          AND o.status = 'cancelled'
                         THEN 1 ELSE 0 END)
        / NULLIF(SUM(CASE WHEN o.order_date BETWEEN '2026-08-01' AND '2026-09-30'
                          THEN 1 ELSE 0 END), 0), 2
    ) AS p1_rate_pct,

    CASE
        WHEN SUM(CASE WHEN o.order_date BETWEEN '2026-08-01' AND '2026-09-30'
                      THEN 1 ELSE 0 END) >= 20
        THEN 'Reliable'
        ELSE 'Below 20 orders'
    END AS p1_reliability,

    SUM(CASE WHEN o.order_date BETWEEN '2026-10-01' AND '2026-11-30'
             THEN 1 ELSE 0 END) AS p2_orders,

    SUM(CASE WHEN o.order_date BETWEEN '2026-10-01' AND '2026-11-30'
              AND o.status = 'cancelled'
             THEN 1 ELSE 0 END) AS p2_cancelled,

    ROUND(
        100.0 * SUM(CASE WHEN o.order_date BETWEEN '2026-10-01' AND '2026-11-30'
                          AND o.status = 'cancelled'
                         THEN 1 ELSE 0 END)
        / NULLIF(SUM(CASE WHEN o.order_date BETWEEN '2026-10-01' AND '2026-11-30'
                          THEN 1 ELSE 0 END), 0), 2
    ) AS p2_rate_pct,

    CASE
        WHEN SUM(CASE WHEN o.order_date BETWEEN '2026-10-01' AND '2026-11-30'
                      THEN 1 ELSE 0 END) >= 20
        THEN 'Reliable'
        ELSE 'Below 20 orders'
    END AS p2_reliability

FROM stores s

LEFT JOIN orders o
    ON s.store_code = o.store_code
    AND o.order_date BETWEEN '2026-08-01' AND '2026-11-30'

GROUP BY
    s.store_code, s.store_name, s.city, s.store_type

ORDER BY s.store_code;
