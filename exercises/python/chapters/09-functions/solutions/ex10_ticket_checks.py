"""Exercise 10: Ticket checks (solution)"""


def ticket_price(age):
    """Return the price of a cinema ticket, in pounds, for someone of this age."""
    if age < 16:
        return 5
    elif age >= 65:
        return 6
    else:
        return 9


print(ticket_price(8) == 5)
print(ticket_price(16) == 9)
print(ticket_price(64) == 9)
print(ticket_price(65) == 6)
# the ages either side of each boundary are where mistakes hide
print(ticket_price(15) == 5)
print(ticket_price(66) == 6)
