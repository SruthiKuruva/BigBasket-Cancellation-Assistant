import sqlite3

connection = sqlite3.connect("ops.db")

with open("sql/07_high_spenders.sql", encoding="utf-8") as f:
    query = f.read()

cursor = connection.execute(query)

print("customer_id | customer_name | total_delivered_spend")
print("-" * 70)

rows = cursor.fetchall()

for row in rows:
    print(row)

print("\nNumber of high-spending customers:", len(rows))
average_query = """
SELECT AVG(customer_spend)
FROM (
    SELECT SUM(order_value) AS customer_spend
    FROM orders
    WHERE status = 'delivered'
      AND customer_id IS NOT NULL
    GROUP BY customer_id
)
"""

average = connection.execute(average_query).fetchone()[0]

print("Average delivered spending per registered customer:", round(average, 2))

connection.close()