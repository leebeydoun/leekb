"""Exercise 10: Ticket checks

A cinema charges by age:

- under 16: £5
- 16 to 64: £9
- 65 and over: £6

ticket_price is meant to follow these rules, and the lines at the bottom check it. Each check calls
the function with an age whose price you know and prints whether the result matches. Every line
should print True.

1. Run the program and find the check that prints False.
2. Add two more checks at the bottom, one for age 15 and one for age 66.
3. Fix ticket_price so every check prints True.
"""


def ticket_price(age):
    """Return the price of a cinema ticket, in pounds, for someone of this age."""
    if age < 16:
        return 5
    elif age > 65:
        return 6
    else:
        return 9


print(ticket_price(8) == 5)
print(ticket_price(16) == 9)
print(ticket_price(64) == 9)
print(ticket_price(65) == 6)
