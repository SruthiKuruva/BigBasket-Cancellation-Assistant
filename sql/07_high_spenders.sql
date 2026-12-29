SELECT
    c.customer_id,
    c.customer_name,
    SUM(o.order_value) AS total_delivered_spend
FROM customers c
JOIN orders o
    ON c.customer_id = o.customer_id
WHERE o.status = 'delivered'
GROUP BY c.customer_id, c.customer_name
HAVING SUM(o.order_value) > (
    SELECT AVG(customer_spend)
    FROM (
        SELECT
            SUM(order_value) AS customer_spend
        FROM orders
        WHERE status = 'delivered'
          AND customer_id IS NOT NULL
        GROUP BY customer_id
    )
)
ORDER BY total_delivered_spend DESC;