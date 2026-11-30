"""Exercise 2: Shopping list (solution)"""

items = []
item = input("Item: ")
while item != "":
    items.append(item)
    item = input("Item: ")

print(f"{len(items)} items:")
for item in items:
    print(f"- {item}")
