import csv
import json
from pathlib import Path

project_root = Path(__file__).resolve().parent.parent

csv_file = project_root / "data" / "raw" / "orders.csv"
json_file = project_root / "data" / "raw" / "orders.json"

orders = []

with csv_file.open("r", newline="", encoding="utf-8") as file:
    reader = csv.DictReader(file)

    for row in reader:
        row["Order ID"] = int(row["Order ID"])
        row["amount"] = int(row["amount"])
        orders.append(row)

with json_file.open("w", encoding="utf-8") as file:
    json.dump(orders, file, indent=4)

print(f"Saved to: {json_file}")
