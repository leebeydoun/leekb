"""Exercise 8: Stock check (debugging exercise)

This program should print:

    apples: in stock
    pears: sold out
    plums: in stock

It stops with a KeyError instead. Read the whole traceback, from the bottom entry upwards, to find
the line that really needs to change. The in_stock function is correct, so leave it as it is.
"""

stock = {"apples": 12, "pears": 0, "plums": 5}


def in_stock(item):
    return stock[item] > 0


def report(items):
    for item in items:
        if in_stock(item):
            print(f"{item}: in stock")
        else:
            print(f"{item}: sold out")


report(["apples", "Pears", "plums"])
