import sqlite3
import statistics

conn = sqlite3.connect("ops.db")
cur = conn.cursor()

print("CUSTOMERS WITH NO ORDERS:",
      cur.execute("""
      SELECT COUNT(*) FROM customers c
      WHERE NOT EXISTS (
          SELECT 1 FROM orders o
          WHERE o.customer_id = c.customer_id
      )
      """).fetchone()[0])

values = [r[0] for r in cur.execute(
    "SELECT order_value FROM orders ORDER BY order_value"
)]
print("CLEAN ORDERS:", len(values))
print("MEAN:", round(statistics.mean(values), 2))
print("MEDIAN:", statistics.median(values))

print("\nP2 SIGN-UP CHANNELS INCLUDING UNREGISTERED:")
for row in cur.execute("""
SELECT
    CASE
        WHEN o.customer_id IS NULL THEN 'Unregistered'
        WHEN c.customer_id IS NULL THEN 'No customer match'
        ELSE c.sign_up_channel
    END,
    COUNT(*),
    SUM(CASE WHEN o.status = 'cancelled' THEN 1 ELSE 0 END),
    ROUND(100.0 * SUM(CASE WHEN o.status = 'cancelled' THEN 1 ELSE 0 END)
          / COUNT(*), 2)
FROM orders o
LEFT JOIN customers c ON o.customer_id = c.customer_id
WHERE o.order_date >= '2026-10-01'
  AND o.order_date < '2026-12-01'
GROUP BY 1
ORDER BY 1
"""):
    print(row)

conn.close()
