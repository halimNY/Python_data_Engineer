import csv
from pathlib import Path

project_root = Path(__file__).resolve().parent.parent
input_file = project_root / "data" / "raw" / "orders.csv"

with input_file.open("r", newline="", encoding="utf-8") as file:
    reader = csv.reader(file)

    for row in reader:
        print(row)
