"""Exercise 2: Shopping list (solution)"""

count = 0
with open("shopping.txt", encoding="utf-8") as file:
    for line in file:
        # strip removes the newline and any spaces around the item
        item = line.strip()
        if item == "":
            continue
        count += 1
        print(f"{count}. {item}")
print(f"{count} items")
