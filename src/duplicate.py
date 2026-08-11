# duplicate
order_ids = [
    101,
    102,
    103,
    104,
    105,
    101,
    102,
    106,
    107,
    108,
    109,
    110,
    101,
    102,
    103,
    101,
    101,
]
unique_order_ids = list(set(order_ids))

unique_order_ids2 = set(order_ids)
print("Unique Order IDs:", unique_order_ids)
print("Unique Order IDs (using set):", unique_order_ids2)
