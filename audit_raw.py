
import csv
from collections import Counter

with open("orders_raw.csv", newline="", encoding="utf-8") as f:
    rows = list(csv.DictReader(f))

print("RAW DATA AUDIT")
print("-------------------------")
print("Total data rows:", len(rows))

ids = [r["order_id"].strip() for r in rows]
counts = Counter(ids)

print("Unique order IDs:", len(counts))
print("Duplicate extra rows:", sum(n - 1 for n in counts.values() if n > 1))

# Check order values
blank_values = 0
negative_values = 0
very_high_values = 0

for r in rows:
    value = r["order_value"].strip().replace("₹", "").replace(",", "")
    if not value:
        blank_values += 1
    else:
        try:
            number = float(value)
            if number < 0:
                negative_values += 1
            if number > 100000:
                very_high_values += 1
        except ValueError:
            print("Unrecognised value:", value)

print("Blank order values:", blank_values)
print("Negative order values:", negative_values)
print("Values above 100000:", very_high_values)

# Check ratings
ratings = Counter(r["rating"].strip() for r in rows)
print("Rating value counts:", dict(ratings))

# Check statuses and cities
print("Status variations:", dict(Counter(r["status"].strip() for r in rows)))
print("City variations:", dict(Counter(r["city"].strip() for r in rows)))

print("Blank customer IDs:", sum(not r["customer_id"].strip() for r in rows))
