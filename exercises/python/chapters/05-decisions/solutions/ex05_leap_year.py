"""Exercise 5: Leap year (solution)"""

year = int(input("Year: "))
# divisible by 4 but not by 100, or divisible by 400
if (year % 4 == 0 and year % 100 != 0) or year % 400 == 0:
    print(f"{year} is a leap year.")
else:
    print(f"{year} is not a leap year.")
