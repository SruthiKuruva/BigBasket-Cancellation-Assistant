import sqlite3
from pathlib import Path

conn = sqlite3.connect("ops.db")
sql = Path("sql/08_extra_facts.sql").read_text(encoding="utf-8")

# Remove SQL comment lines before splitting statements.
lines = [
    line for line in sql.splitlines()
    if not line.strip().startswith("--")
]
sql = "\n".join(lines)

for i, statement in enumerate(sql.split(";"), start=1):
    statement = statement.strip()
    if not statement:
        continue

    print(f"\nQUERY {i}")
    cursor = conn.execute(statement)
    print(cursor.fetchall())

conn.close()
