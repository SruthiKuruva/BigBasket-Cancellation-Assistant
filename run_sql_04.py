import sqlite3

connection = sqlite3.connect("ops.db")

with open("sql/04_store_type_channel.sql", encoding="utf-8") as f:
    query = f.read()

cursor = connection.execute(query)

print(" | ".join(column[0] for column in cursor.description))
print("-" * 100)

for row in cursor.fetchall():
    print(row)

connection.close()