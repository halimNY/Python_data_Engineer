import json
from pathlib import Path

project_root = Path(__file__).resolve().parent.parent
json_file = project_root / "data" / "raw" / "orders.json"

with json_file.open("r", encoding="utf-8") as file:
    orders = json.load(file)

for order in orders:
    print(order)

for order in orders:
    print(order["Customer Name"], order["amount"])
