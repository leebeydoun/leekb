"""Exercise 10: Fix the average (solution)

Python divides before it adds, so the old line worked out 60 + 70 + (80 / 3), which is 156.7.
Brackets make Python add the three marks first, as step 2 of the plan says.
"""

# 1. Ask for the three marks
first = int(input("First mark: "))
second = int(input("Second mark: "))
third = int(input("Third mark: "))

# 2. Add them up and divide the total by 3
average = (first + second + third) / 3

# 3. Print the average to one decimal place
print(f"Average: {average:.1f}")
