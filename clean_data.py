
import csv
from collections import Counter
from datetime import datetime

# 1. Read the original raw data
with open("orders_raw.csv", newline="", encoding="utf-8") as f:
    raw = list(csv.DictReader(f))

print("Original rows:", len(raw))

# 2. Remove duplicate order IDs
seen = set()
unique = []

for row in raw:
    order_id = row["order_id"].strip()

    if order_id not in seen:
        seen.add(order_id)
        unique.append(row)

print("After removing duplicates:", len(unique))

# 3. Define city name corrections
city_map = {
    "hyderabad": "Hyderabad",
    "hyd": "Hyderabad",
    "hyderbad": "Hyderabad",
    "vijayawada": "Vijayawada",
    "visakhapatnam": "Visakhapatnam",
    "vizag": "Visakhapatnam",
    "guntur": "Guntur",
    "warangal": "Warangal"
}

cleaned = []
quarantined = []

# 4. Clean each unique record
for row in unique:
    item = row.copy()

    # Clean order value
    value = item["order_value"].strip()
    value = value.replace("₹", "").replace(",", "")

    if not value:
        quarantined.append({
            **item, "reason": "Blank order value"
        })
        continue

    try:
        number = float(value)
    except ValueError:
        quarantined.append({
            **item, "reason": "Invalid order value"
        })
        continue

    if number < 0:
        quarantined.append({
            **item, "reason": "Negative order value"
        })
        continue

    if number > 100000:
        quarantined.append({
            **item, "reason": "Unusually high order value"
        })
        continue

    item["order_value"] = str(int(number))

    # Standardize city
    city_key = item["city"].strip().casefold()
    item["city"] = city_map.get(city_key, "UNKNOWN")

    # Standardize status
    status = item["status"].strip().casefold()

    if status in ("cancelled", "canceled"):
        item["status"] = "cancelled"
    elif status == "delivered":
        item["status"] = "delivered"
    else:
        quarantined.append({
            **item, "reason": "Unknown order status"
        })
        continue

    # Standardize date
    date_text = item["order_date"].strip()
    parsed_date = None

    for fmt in ("%Y-%m-%d", "%d/%m/%Y", "%d-%b-%Y"):
        try:
            parsed_date = datetime.strptime(date_text, fmt)
            break
        except ValueError:
            pass

    if parsed_date is None:
        quarantined.append({
            **item, "reason": "Invalid order date"
        })
        continue

    item["order_date"] = parsed_date.strftime("%Y-%m-%d")

    # Standardize delivery date
    delivery = item["delivery_date"].strip()

    if delivery:
        parsed_delivery = None

        for fmt in ("%Y-%m-%d", "%d/%m/%Y", "%d-%b-%Y"):
            try:
                parsed_delivery = datetime.strptime(delivery, fmt)
                break
            except ValueError:
                pass

        if parsed_delivery is None:
            quarantined.append({
                **item, "reason": "Invalid delivery date"
            })
            continue

        item["delivery_date"] = parsed_delivery.strftime("%Y-%m-%d")

    # Invalid ratings become missing, not deleted orders
    rating = item["rating"].strip()

    if rating not in ("1", "2", "3", "4", "5"):
        item["rating"] = ""

    # Preserve blank customer IDs as unregistered orders
    item["customer_id"] = item["customer_id"].strip()

    cleaned.append(item)

# 5. Save cleaned orders
fields = [
    "order_id", "customer_id", "store_code", "city",
    "order_date", "order_value", "status",
    "delivery_date", "rating"
]

with open("clean_orders.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=fields)
    writer.writeheader()
    writer.writerows(cleaned)

# 6. Save quarantined orders
with open("quarantined_orders.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=fields + ["reason"])
    writer.writeheader()
    writer.writerows(quarantined)

# 7. Print validation results
print("\nCLEANING VALIDATION")
print("-------------------------")
print("Raw rows:", len(raw))
print("Duplicate extra rows:", len(raw) - len(unique))
print("Quarantined rows:", len(quarantined))
print("Clean rows:", len(cleaned))
print("Reconciliation:", len(raw) - (len(raw) - len(unique)) - len(quarantined))

print("Duplicate IDs remaining:",
      len(cleaned) - len(set(r["order_id"] for r in cleaned)))

print("Blank order values remaining:",
      sum(not r["order_value"] for r in cleaned))

print("Negative values remaining:",
      sum(int(r["order_value"]) < 0 for r in cleaned))

print("Unknown cities:",
      sum(r["city"] == "UNKNOWN" for r in cleaned))

print("Status counts:",
      dict(Counter(r["status"] for r in cleaned)))

print("Quarantine reasons:",
      dict(Counter(r["reason"] for r in quarantined)))

print("\nCreated clean_orders.csv and quarantined_orders.csv")
