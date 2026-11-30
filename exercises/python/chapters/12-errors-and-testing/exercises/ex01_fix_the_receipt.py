"""Exercise 1: Fix the receipt (debugging exercise)

This program should print:

    Items: 2
    First item: tea
    Cake costs 2.25

Three of its lines raise a different exception each. Run the program, read the last line of
the traceback, fix the line it points to, and repeat until all three lines print.
"""

prices = {"tea": 1.5, "cake": 2.25}
order = ["tea", "cake"]

print("Items: " + len(order))
print("First item: " + order[2])
cake_price = prices["Cake"]
print(f"Cake costs {cake_price}")
