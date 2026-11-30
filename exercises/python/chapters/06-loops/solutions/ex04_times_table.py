"""Exercise 4: Times table (solution)"""

table = int(input("Which times table? "))
# range stops before its second number, so 13 gives 1 to 12
for number in range(1, 13):
    print(f"{table} x {number} = {table * number}")
