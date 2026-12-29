
import sqlite3

con = sqlite3.connect("ops.db")

print("PERIOD-WISE CANCELLATION CHECK")

query = """
SELECT
    CASE
        WHEN order_date >= '2026-08-01'
         AND order_date < '2026-10-01' THEN 'P1 Aug-Sep'
        WHEN order_date >= '2026-10-01'
         AND order_date < '2026-12-01' THEN 'P2 Oct-Nov'
    END AS period,
    COUNT(*) AS total_orders,
    SUM(CASE WHEN LOWER(TRIM(status)) = 'cancelled'
             THEN 1 ELSE 0 END) AS cancelled_orders,
    ROUND(
        100.0 * SUM(CASE WHEN LOWER(TRIM(status)) = 'cancelled'
                          THEN 1 ELSE 0 END) / COUNT(*), 2
    ) AS cancellation_rate
FROM orders
GROUP BY period
ORDER BY period;
"""

for row in con.execute(query):
    print(row)

print("\nTOTAL STATUS COUNTS")
for row in con.execute("""
    SELECT LOWER(TRIM(status)), COUNT(*)
    FROM orders
    GROUP BY LOWER(TRIM(status))
"""):
    print(row)

con.close()
