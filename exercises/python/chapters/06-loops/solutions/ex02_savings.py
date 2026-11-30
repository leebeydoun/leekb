"""Exercise 2: Savings that never finish (solution)"""

savings = 0
weeks = 0
# savings goes 90, 105, ... and never equals 100, so test for "less than" instead of "not equal"
while savings < 100:
    savings = savings + 15
    weeks = weeks + 1
print(f"After {weeks} weeks Sam has {savings} pounds.")
