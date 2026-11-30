"""Exercise 13: Order line (solution)"""

item = "  TEA "
quantity = "3"
price = "2.50"

cost = int(quantity) * float(price)
print(quantity, "x", item.strip().lower(), "=", cost)
