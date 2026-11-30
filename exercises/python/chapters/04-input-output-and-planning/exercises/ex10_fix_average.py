"""Exercise 10: Fix the average (debugging exercise)

This program should work out the average of three test marks. The plan was:

1. Ask for the three marks.
2. Add them up and divide the total by 3.
3. Print the average to one decimal place.

A worked example by hand: for 60, 70 and 80 the total is 210, and 210 divided by 3 is 70. So the
whole run should look like this:

    First mark: 60
    Second mark: 70
    Third mark: 80
    Average: 70.0

The program prints a different average. Compare it with the plan, find the step that went wrong,
and fix it.
"""

# 1. Ask for the three marks
first = int(input("First mark: "))
second = int(input("Second mark: "))
third = int(input("Third mark: "))

# 2. Add them up and divide the total by 3
average = first + second + third / 3

# 3. Print the average to one decimal place
print(f"Average: {average:.1f}")
