"""Exercise 5: Tip (solution)"""

answer = input("Bill in pounds: ")
try:
    bill = float(answer)
except ValueError:
    print("That isn't an amount of money.")
else:
    print(f"A 10% tip is £{bill * 0.1:.2f}.")
finally:
    print("Thank you for visiting.")
