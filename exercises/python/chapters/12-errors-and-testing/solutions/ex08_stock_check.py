"""Exercise 8: Stock check (solution)"""

stock = {"apples": 12, "pears": 0, "plums": 5}


def in_stock(item):
    return stock[item] > 0


def report(items):
    for item in items:
        if in_stock(item):
            print(f"{item}: in stock")
        else:
            print(f"{item}: sold out")


# the dictionary's keys are lower case, so the list must match them exactly
report(["apples", "pears", "plums"])
