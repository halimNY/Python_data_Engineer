from utils.transform import transform_orders


transformed_orders = [
    {"Order ID": 1, "Customer Name": "Alice", "amount": "250", "country": "usa"},
    {"Order ID": 2, "Customer Name": "Bob", "amount": "150", "country": "canada"},
    {"Order ID": 3, "Customer Name": "Charlie", "amount": "300", "country": "uk"},
]

transformed_main_orders = transform_orders(transformed_orders)
print(transformed_main_orders)
