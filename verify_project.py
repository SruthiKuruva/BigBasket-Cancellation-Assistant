
import sqlite3
import csv

# 1. Check database integrity
connection = sqlite3.connect("ops.db")

print("DATABASE INTEGRITY:")
print(connection.execute("PRAGMA integrity_check").fetchone()[0])

# 2. Display database tables and row counts
print("\nDATABASE TABLES:")

tables = connection.execute(
    "SELECT name FROM sqlite_master WHERE type='table'"
).fetchall()

for table in tables:
    table_name = table[0]
    count = connection.execute(
        f'SELECT COUNT(*) FROM "{table_name}"'
    ).fetchone()[0]

    print(table_name, ":", count)

connection.close()

# 3. Check cleaned CSV
with open("clean_orders.csv", encoding="utf-8-sig", newline="") as file:
    rows = list(csv.DictReader(file))

order_ids = [row["order_id"] for row in rows]

print("\nCLEAN CSV ROWS:", len(rows))
print("DUPLICATE ORDER IDs:", len(order_ids) - len(set(order_ids)))
print("EXPECTED CLEAN ROWS: 1587")
