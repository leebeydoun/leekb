"""Exercise 14: Seating plan (solution)"""

seats = [
    ["Ada", "-", "Ben"],
    ["-", "-", "Cleo"],
    ["Dev", "Eve", "-"],
]

empty = 0
for number, row in enumerate(seats, start=1):
    line = " ".join(row)
    print(f"Row {number}: {line}")
    empty = empty + row.count("-")
print(f"Empty seats: {empty}")
