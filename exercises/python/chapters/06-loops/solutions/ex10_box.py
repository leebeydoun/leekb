"""Exercise 10: Draw a box (solution)"""

width = int(input("Width: "))
height = int(input("Height: "))
for row in range(1, height + 1):
    line = ""
    for column in range(1, width + 1):
        if row == 1 or row == height or column == 1 or column == width:
            line += "#"
        else:
            line += "."
    print(line)
