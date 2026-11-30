"""Exercise 7: The largest number (solution)"""

count = int(input("How many numbers? "))
# start from the first number typed, not 0, so a list of negative numbers works
largest = int(input("Number: "))
for turn in range(count - 1):
    number = int(input("Number: "))
    if number > largest:
        largest = number
print(f"The largest is {largest}.")
