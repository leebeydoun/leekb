"""Exercise 6: Carpet

Fill in the two functions so they return their answers. Neither function should print anything.

- area(width, length) returns the area of a rectangular floor, in square metres.
- carpet_cost(width, length, price=12) returns the cost of carpeting that floor, in pounds, when
  each square metre costs price pounds. Call area inside it, instead of multiplying width by length
  again.

With both functions working, the program prints:

    A 3 by 4 room is 12 square metres.
    Carpet costs £144.
    Carpet costs £240 at £20 a square metre.
"""


def area(width, length):
    pass


def carpet_cost(width, length, price=12):
    pass


print(f"A 3 by 4 room is {area(3, 4)} square metres.")
print(f"Carpet costs £{carpet_cost(3, 4)}.")
print(f"Carpet costs £{carpet_cost(3, 4, price=20)} at £20 a square metre.")
