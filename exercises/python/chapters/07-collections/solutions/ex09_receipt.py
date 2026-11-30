"""Exercise 9: Receipt (solution)"""

basket = [("Bread", 120), ("Milk", 95), ("Eggs", 210)]

total = 0
for name, price in basket:
    print(f"{name}: {price}p")
    total = total + price
print(f"Total: {total}p")
