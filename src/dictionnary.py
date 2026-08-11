raw_api_response = {
    "order_id": 12345,
    "customeer": {
        "id": "CUST001",
        "name": "John Doe",
    },
    "items": [
        {"item_id": "ITEM001", "name": "Widget A", "quantity": 2, "price": 10.0},
        {"item_id": "ITEM002", "name": "Widget B", "quantity": 1, "price": 20.0},
    ],
    "total_amount": 40.0,
    "status": "shipped",
    "shipping_address": {
        "street": "123 Main St",
        "city": "Anytown",
        "state": "CA",
        "zip": "12345",
    },
    "payment_method": "credit_card",
    "order_date": "2023-10-01T12:34:56Z",
    "delivery_date": "2023-10-05T15:00:00Z",
    "tracking_number": "TRACK123456789",
    "customer_notes": "Please leave the package at the front door.",
}

structured_data = {
    "order_id": raw_api_response["order_id"],
    "customer_id": raw_api_response["customeer"]["id"],
    "customer_name": raw_api_response["customeer"]["name"],
    "items_total_price": sum(
        item["quantity"] * item["price"] for item in raw_api_response["items"]
    ),
    "total_amount": raw_api_response["total_amount"],
    "status": raw_api_response["status"],
    "shipping_address": raw_api_response["shipping_address"],
}
print(structured_data)
