"""Exercise 8: Fix the coffee budget (solution)

int only accepts whole numbers, so int("2.80") stops with
ValueError: invalid literal for int() with base 10: '2.80'.
A price can have a decimal point, so it needs float. The number of cups is a whole number, so int
is right for that one.
"""

price = float(input("Price of one coffee (£): "))
cups = int(input("Cups per week: "))
print(f"That's £{price * cups:.2f} a week.")
