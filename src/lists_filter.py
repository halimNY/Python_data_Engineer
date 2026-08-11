orders = [
    {"order_id": 1, "customer": "Alice", "amount": 250},
    {"order_id": 2, "customer": "Bob", "amount": 150},
    {"order_id": 3, "customer": "Charlie", "amount": 300},
    {"order_id": 4, "customer": "David", "amount": 200},
    {"order_id": 5, "customer": "Eve", "amount": 350},
]

in_order = []

for order in orders:
    if order["amount"] > 200:
        in_order.append(order)


print(in_order)
