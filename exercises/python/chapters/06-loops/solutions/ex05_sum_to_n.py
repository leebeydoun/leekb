"""Exercise 5: Add up to a number (solution)"""

last = int(input("Add up to: "))
total = 0
# last + 1, because range stops before its second number
for number in range(1, last + 1):
    total += number
print(f"The total of 1 to {last} is {total}.")
