import sqlite3

connection = sqlite3.connect("ops.db")

with open("sql/06_never_ordered.sql", encoding="utf-8") as f:
    query = f.read()

cursor = connection.cursor()

print("NOT IN result:")
cursor.execute(query.split(";")[0])
print(cursor.fetchone())

print("\nNOT EXISTS result:")
cursor.execute(query.split(";")[1])
print(cursor.fetchone())

connection.close()