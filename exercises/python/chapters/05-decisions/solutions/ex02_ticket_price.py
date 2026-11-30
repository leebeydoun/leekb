"""Exercise 2: Ticket price (solution)"""

age = int(input("Age: "))
if age < 12:
    print("Child ticket: £5")
elif age < 65:
    # only reached when age < 12 was False, so age is at least 12 here
    print("Adult ticket: £9")
else:
    print("Senior ticket: £6")
