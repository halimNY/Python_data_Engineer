import csv
import json


class DataPipeline:
    # inizialization
    def __init__(self, config_file):
        with open(config_file) as f:
            config = json.load(f)
        self.input_file = config["input_file"]
        self.output_file = config["output_file"]

    # extract data
    def extract_data(self):
        print(f"Extracting data from {self.input_file}")
        data = []
        with open(self.input_file, newline="", encoding="utf-8") as csvfile:
            reader = csv.DictReader(csvfile)
            for row in reader:
                data = list(reader)
        return data

    # transform data
    def transform_data(self, data):
        print("Transforming data...")
        transformed_data = []
        for row in data:
            if row["amount"] not in (None, "", "Null"):
                row["amount"] = float(row["amount"])
                transformed_data.append(row)
        return transformed_data

    # load data
    def load_data(self, data):
        print(f"Writing transformed data to {self.output_file}...")
        with open(self.output_file, "w", newline="", encoding="utf-8") as csvfile:
            fieldnames = data[0].keys() if data else []
            writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
            writer.writeheader()
            for row in data:
                writer.writerow(row)

    # Orchestration flow
    def run_pipeline(self):
        data = self.extract_data()
        transformed_data = self.transform_data(data)
        self.load_data(transformed_data)


pipeline = DataPipeline("config.json")
pipeline.run_pipeline()
