import json

data = {
    "orders": [
        {
            "order_id": 1,
            "items": [{"sku": "A123", "quantity": 2}, {"sku": "B456", "quantity": 1}],
        },
        {"order_id": 2, "items": [{"sku": "C789", "quantity": 3}]},
        {
            "order_id": 3,
            "items": [{"sku": "D012", "quantity": 1}, {"sku": "E345", "quantity": 4}],
        },
    ]
}

with open("orders.json", "w") as json_file:
    json.dump(data, json_file, indent=4)
