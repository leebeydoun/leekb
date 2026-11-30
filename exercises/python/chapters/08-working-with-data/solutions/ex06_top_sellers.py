"""Exercise 6: Top sellers (solution)"""

sales = [
    {"item": "scarf", "quantity": 4},
    {"item": "hat", "quantity": 6},
    {"item": "gloves", "quantity": 3},
    {"item": "scarf", "quantity": 5},
    {"item": "socks", "quantity": 9},
    {"item": "gloves", "quantity": 8},
    {"item": "hat", "quantity": 5},
    {"item": "belt", "quantity": 2},
]

totals = {}
for sale in sales:
    totals[sale["item"]] = totals.get(sale["item"], 0) + sale["quantity"]

# the minus sign puts the biggest totals first, and ties fall back to alphabetical order
ranking = sorted([(-total, item) for item, total in totals.items()])

place = 1
for minus_total, item in ranking[:3]:
    print(f"{place}. {item}: {-minus_total}")
    place = place + 1
