import csv
from pathlib import Path

project_root = Path(__file__).resolve().parent.parent
input_file = project_root / "data" / "raw" / "orders.csv"
output_file = project_root / "data" / "raw" / "orders.txt"

with input_file.open("r", newline="", encoding="utf-8") as csv_file:
    reader = csv.reader(csv_file)

    with output_file.open("w", encoding="utf-8") as txt_file:
        for row in reader:
            txt_file.write(", ".join(row) + "\n")

print(f"Saved to: {output_file}")
