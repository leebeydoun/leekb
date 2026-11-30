"""Exercise 7: Check the age (solution)"""

answer = input("Age: ")
if answer.isdigit():
    # every character is a digit, so int can convert it
    age = int(answer)
    print(f"Next year you'll be {age + 1}.")
else:
    print("Please type your age in digits, such as 12.")
