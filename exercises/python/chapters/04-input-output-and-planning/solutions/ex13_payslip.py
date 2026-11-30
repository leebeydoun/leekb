"""Exercise 13: A weekly payslip (solution)"""

name = input("Name: ")
rate = float(input("Hourly rate (£): "))
hours = float(input("Hours this week: "))

name = name.strip().title()
pay = rate * hours

print(f"Payslip for {name}")
print(f"{'Hourly rate':<14}{rate:>10,.2f}")
print(f"{'Hours':<14}{hours:>10,.2f}")
print(f"{'Pay':<14}{pay:>10,.2f}")
