-- 08_extra_facts.sql
-- Additional data-quality and operational facts.

-- 1. Confirm the cleaned order date range and total order count.
SELECT
    MIN(order_date) AS first_order_date,
    MAX(order_date) AS last_order_date,
    COUNT(*) AS total_orders
FROM orders;

-- 2. Check how many cancelled orders have a delivery date.
SELECT
    COUNT(*) AS cancelled_orders,
    SUM(CASE WHEN delivery_date IS NOT NULL
             AND TRIM(delivery_date) <> ''
             THEN 1 ELSE 0 END) AS cancelled_with_delivery_date
FROM orders
WHERE status = 'cancelled';

-- 3. Check rating completeness.
SELECT
    COUNT(*) AS total_orders,
    SUM(CASE WHEN rating IS NULL THEN 1 ELSE 0 END) AS missing_ratings,
    ROUND(
        100.0 * SUM(CASE WHEN rating IS NULL THEN 1 ELSE 0 END)
        / COUNT(*), 2
    ) AS missing_rating_pct
FROM orders;

-- 4. Check order status distribution.
SELECT
    status,
    COUNT(*) AS order_count
FROM orders
GROUP BY status
ORDER BY status;

-- 5. Mean website sign-up orders per reliable Dark Store, by period.
WITH periods AS (
    SELECT 'P1' AS period, '2026-08-01' AS start_date, '2026-09-30' AS end_date
    UNION ALL
    SELECT 'P2', '2026-10-01', '2026-11-30'
),
store_period AS (
    SELECT
        p.period,
        s.store_code,
        s.store_name,
        s.store_type,
        COUNT(o.order_id) AS total_orders,
        SUM(CASE WHEN c.sign_up_channel = 'website'
                 THEN 1 ELSE 0 END) AS website_orders
    FROM periods p
    CROSS JOIN stores s
    LEFT JOIN orders o
        ON o.store_code = s.store_code
       AND o.order_date BETWEEN p.start_date AND p.end_date
    LEFT JOIN customers c
        ON c.customer_id = o.customer_id
    GROUP BY p.period, s.store_code, s.store_name, s.store_type
)
SELECT
    period,
    COUNT(*) AS reliable_dark_stores,
    ROUND(AVG(website_orders), 2) AS mean_website_orders_per_reliable_dark_store
FROM store_period
WHERE store_type = 'Dark Store'
  AND total_orders >= 20
GROUP BY period
ORDER BY period;

-- 6. Vijayawada Central: website sign-up orders versus other orders in P2.
SELECT
    CASE WHEN c.sign_up_channel = 'website'
         THEN 'Website sign-up'
         ELSE 'Other or unregistered'
    END AS customer_group,
    COUNT(*) AS orders,
    SUM(CASE WHEN o.status = 'cancelled' THEN 1 ELSE 0 END) AS cancelled,
    ROUND(
        100.0 * SUM(CASE WHEN o.status = 'cancelled' THEN 1 ELSE 0 END)
        / COUNT(*), 1
    ) AS cancellation_rate_pct
FROM orders o
JOIN stores s ON s.store_code = o.store_code
LEFT JOIN customers c ON c.customer_id = o.customer_id
WHERE s.store_name = 'Vijayawada Central'
  AND o.order_date BETWEEN '2026-10-01' AND '2026-11-30'
GROUP BY customer_group
ORDER BY customer_group;

-- 7. P2 orders outside the Dark Store + Website sign-up group.
SELECT
    COUNT(*) AS p2_total_orders,
    SUM(CASE WHEN s.store_type = 'Dark Store'
                  AND c.sign_up_channel = 'website'
             THEN 1 ELSE 0 END) AS dark_store_website_orders,
    SUM(CASE WHEN NOT (
                  s.store_type = 'Dark Store'
                  AND c.sign_up_channel = 'website'
             )
             THEN 1 ELSE 0 END) AS orders_outside_group
FROM orders o
JOIN stores s ON s.store_code = o.store_code
LEFT JOIN customers c ON c.customer_id = o.customer_id
WHERE o.order_date BETWEEN '2026-10-01' AND '2026-11-30';

-- 8. Stores below the 20-order reliability threshold in P2.
-- Includes stores with zero orders.
SELECT
    s.store_code,
    s.store_name,
    s.city,
    s.store_type,
    s.date_opened,
    COUNT(o.order_id) AS p2_orders
FROM stores s
LEFT JOIN orders o
    ON o.store_code = s.store_code
   AND o.order_date BETWEEN '2026-10-01' AND '2026-11-30'
GROUP BY s.store_code, s.store_name, s.city, s.store_type, s.date_opened
HAVING COUNT(o.order_id) < 20
ORDER BY p2_orders, s.store_name;

-- 9. Mean rating per period among delivered orders with a recorded rating.
SELECT
    CASE
        WHEN order_date BETWEEN '2026-08-01' AND '2026-09-30' THEN 'P1'
        WHEN order_date BETWEEN '2026-10-01' AND '2026-11-30' THEN 'P2'
    END AS period,
    COUNT(rating) AS rated_delivered_orders,
    ROUND(AVG(rating), 2) AS mean_rating
FROM orders
WHERE status = 'delivered'
  AND rating IS NOT NULL
  AND order_date BETWEEN '2026-08-01' AND '2026-11-30'
GROUP BY period
ORDER BY period;

