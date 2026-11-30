"""Exercise 1: Paint tins (solution)"""

import math

width = float(input("Wall width in metres: "))
height = float(input("Wall height in metres: "))
area = width * height
# math.ceil rounds up, so 2.16 tins becomes 3
tins = math.ceil(area / 5)

print(f"Area: {round(area, 1)} square metres")
print(f"Tins needed: {tins}")
