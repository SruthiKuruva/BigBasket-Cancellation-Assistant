WITH company_rate AS (
    SELECT
        100.0 * SUM(CASE WHEN status = 'cancelled' THEN 1 ELSE 0 END)
        / COUNT(*) AS company_rate_pct
    FROM orders
    WHERE order_date BETWEEN '2026-10-01' AND '2026-11-30'
),

store_rates AS (
    SELECT
        s.store_code,
        s.store_name,
        s.city,
        COUNT(o.order_id) AS p2_orders,
        SUM(CASE WHEN o.status = 'cancelled' THEN 1 ELSE 0 END)
            AS p2_cancelled,
        ROUND(
            100.0 * SUM(CASE WHEN o.status = 'cancelled' THEN 1 ELSE 0 END)
            / NULLIF(COUNT(o.order_id), 0),
            2
        ) AS p2_rate_pct
    FROM stores s
    LEFT JOIN orders o
        ON s.store_code = o.store_code
        AND o.order_date BETWEEN '2026-10-01' AND '2026-11-30'
    GROUP BY s.store_code, s.store_name, s.city
)

SELECT
    store_rates.store_code,
    store_rates.store_name,
    store_rates.city,
    store_rates.p2_orders,
    store_rates.p2_cancelled,
    store_rates.p2_rate_pct,
    ROUND(company_rate.company_rate_pct, 2) AS company_rate_pct
FROM store_rates
CROSS JOIN company_rate
WHERE store_rates.p2_orders >= 20
  AND store_rates.p2_rate_pct > company_rate.company_rate_pct
ORDER BY store_rates.p2_rate_pct DESC;