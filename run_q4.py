import sqlite3

conn = sqlite3.connect("ops.db")

query = """
SELECT
    COUNT(*) AS cancelled_orders,
    SUM(o.order_value) AS cancelled_order_value
FROM orders o
JOIN customers c
    ON o.customer_id = c.customer_id
JOIN stores s
    ON o.store_code = s.store_code
WHERE date(o.order_date) >= '2026-10-01'
  AND date(o.order_date) <= '2026-11-30'
  AND LOWER(TRIM(o.status)) = 'cancelled'
  AND LOWER(TRIM(c.sign_up_channel)) = 'website'
  AND s.store_type = 'Dark Store';
"""

result = conn.execute(query).fetchone()

print("Dark Store + Website cancellations:", result[0])
print("Cancelled order value: ₹", result[1])

conn.close()