"""Exercise 9: Triangle of stars (solution)"""

height = int(input("Height: "))
for row in range(1, height + 1):
    line = ""
    # row 1 gets one star, row 2 gets two, and so on
    for star in range(row):
        line += "*"
    print(line)
