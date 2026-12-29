
import csv
import statistics
from collections import defaultdict, Counter

with open("clean_orders.csv", newline="", encoding="utf-8") as f:
    orders = list(csv.DictReader(f))

values = [int(r["order_value"]) for r in orders]
delivered = [r for r in orders if r["status"] == "delivered"]
cancelled = [r for r in orders if r["status"] == "cancelled"]

print("CLEANING REPORT")
print("========================")
print("Total clean orders:", len(orders))
print("Delivered:", len(delivered))
print("Cancelled:", len(cancelled))
print("Cancellation rate (%):", round(len(cancelled) / len(orders) * 100, 2))
print("Mean order value (INR):", round(statistics.mean(values), 2))
print("Median order value (INR):", statistics.median(values))
print("Delivered revenue (INR):", sum(int(r["order_value"]) for r in delivered))
print("Cancelled order value (INR):", sum(int(r["order_value"]) for r in cancelled))

print("\nCITY-WISE STATUS COUNTS")
print("========================")
city_counts = defaultdict(Counter)

for r in orders:
    city_counts[r["city"]][r["status"]] += 1

for city in sorted(city_counts):
    print(city, dict(city_counts[city]))

print("\nADDITIONAL VALIDATION")
print("========================")
print("Unregistered orders:", sum(not r["customer_id"] for r in orders))
print("Missing ratings:", sum(not r["rating"] for r in orders))
print("Cancelled orders with delivery date:",
      sum(bool(r["delivery_date"]) for r in cancelled))
print("Delivered orders without delivery date:",
      sum(not r["delivery_date"] for r in delivered))
print("Date range:", min(r["order_date"] for r in orders),
      "to", max(r["order_date"] for r in orders))
print("Invalid ratings remaining:",
      sum(r["rating"] not in ("", "1", "2", "3", "4", "5") for r in orders))
