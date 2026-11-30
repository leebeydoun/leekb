"""Exercise 9: How much paint? (solution)"""

# 1. Ask for the width and height of the wall, in metres, and the number of coats
width = float(input("Wall width (m): "))
height = float(input("Wall height (m): "))
coats = int(input("Coats: "))

# 2. Work out the area of the wall: the width times the height
area = width * height

# 3. Work out the litres of paint: the area times the coats, divided by 12
litres = area * coats / 12

# 4. Print the area and the litres, each to two decimal places
print(f"Wall area: {area:.2f} square metres")
print(f"Paint needed: {litres:.2f} litres")
