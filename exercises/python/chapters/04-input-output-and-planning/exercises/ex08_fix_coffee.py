"""Exercise 8: Fix the coffee budget (debugging exercise)

This program should work out what a coffee habit costs each week. If the user types 2.80 and 5,
the whole run should look like this:

    Price of one coffee (£): 2.80
    Cups per week: 5
    That's £14.00 a week.

Instead it stops with a ValueError as soon as the price is typed. Run it with those answers, read
the error message, and fix the line it points to.
"""

price = int(input("Price of one coffee (£): "))
cups = int(input("Cups per week: "))
print(f"That's £{price * cups:.2f} a week.")
