"""Exercise 9: Tidy the conditions (solution)"""

temperature = int(input("Temperature: "))
comfortable = 18 <= temperature <= 24
if comfortable:
    print("Comfortable.")
else:
    print("Not comfortable.")
