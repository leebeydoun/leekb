"""Exercise 3: Within budget (solution)"""

products = [
    {"name": "pencil", "price": 0.8},
    {"name": "notebook", "price": 3.5},
    {"name": "rubber", "price": 0.5},
    {"name": "ruler", "price": 2.5},
    {"name": "pen set", "price": 6.0},
]

budget = float(input("Most you'll spend: "))
names = [product["name"] for product in products if product["price"] <= budget]

if len(names) == 0:
    print("Nothing costs that little.")
for name in names:
    print(name)
