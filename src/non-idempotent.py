# Non-idempotent means repeating an operation can change the result each time.
transformed = []


def transform_orders(raw_orders):

    for order in raw_orders:
        transformed.append(
            {
                "order_id": order["Order ID"],
                "amount": float(order["amount"]),
                "country": order["country"].upper(),
            }
        )
        return transformed


sample_orders = [
    {"Order ID": 1, "Customer Name": "Alice", "amount": "250", "country": "usa"},
    {"Order ID": 2, "Customer Name": "Bob", "amount": "150", "country": "canada"},
    {"Order ID": 3, "Customer Name": "Charlie", "amount": "300", "country": "uk"},
]

print(transform_orders(sample_orders))
print(transform_orders(sample_orders))
print(transform_orders(sample_orders))
