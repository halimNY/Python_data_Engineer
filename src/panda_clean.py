import pandas as pd

df = pd.read_csv("data/raw/orders_pandas.csv")
print("DataFrame created from CSV file.")
print(df)
df["amount"] = df["amount"].fillna(0)
print("DataFrame after filling missing values:")
print(df)

df["amount"] = df["amount"].astype(float)
df["Country"] = df["Country"].str.upper()
print(df)
print("test")
country_counts = df.groupby("Country").agg(
    total_amount=("amount", "sum"), order_count=("Order ID", "count")
)
print("Aggregated DataFrame with total amount and order count by country:")
print(country_counts)
