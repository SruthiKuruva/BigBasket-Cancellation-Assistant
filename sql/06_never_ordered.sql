-- Method 1: NOT IN
SELECT COUNT(*) AS not_in_count
FROM customers
WHERE customer_id NOT IN (
    SELECT customer_id
    FROM orders
);

-- Method 2: NOT EXISTS (correct method)
SELECT COUNT(*) AS corrected_count
FROM customers c
WHERE NOT EXISTS (
    SELECT 1
    FROM orders o
    WHERE o.customer_id = c.customer_id
);