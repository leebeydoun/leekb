"""Exercise 6: Carpet (solution)"""


def area(width, length):
    """Return the area of a rectangular floor, in square metres."""
    return width * length


def carpet_cost(width, length, price=12):
    """Return the cost of carpeting the floor, at price pounds a square metre."""
    return area(width, length) * price


print(f"A 3 by 4 room is {area(3, 4)} square metres.")
print(f"Carpet costs £{carpet_cost(3, 4)}.")
print(f"Carpet costs £{carpet_cost(3, 4, price=20)} at £20 a square metre.")
