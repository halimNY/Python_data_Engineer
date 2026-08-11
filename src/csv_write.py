import csv
from pathlib import Path

rows = [
    ["Order ID", "Customer Name", "amount", "country"],
    [1, "Alice", 250, "USA"],
    [2, "Bob", 150, "Canada"],
    [3, "Charlie", 300, "UK"],
]

project_root = Path(__file__).resolve().parent.parent
output_folder = project_root / "data" / "raw"
output_folder.mkdir(parents=True, exist_ok=True)

output_file = output_folder / "orders.csv"

with output_file.open("w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)
    writer.writerows(rows)

print(f"Saved to: {output_file}")
