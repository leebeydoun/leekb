"""Exercise 16: Stock check (solution)"""

stock = {"apples": 5, "pears": 1, "plums": 6}
orders = [("apples", 3), ("pears", 2), ("plums", 4), ("pears", 1), ("apples", 2)]

for item, wanted in orders:
    have = stock[item]
    if have >= wanted:
        stock[item] = have - wanted
        print(f"Sent {wanted} {item}")
    else:
        print(f"Not enough {item}: have {have}, wanted {wanted}")

empty = []
for item, amount in stock.items():
    if amount == 0:
        empty.append(item)
print("Out of stock: " + ", ".join(sorted(empty)))
