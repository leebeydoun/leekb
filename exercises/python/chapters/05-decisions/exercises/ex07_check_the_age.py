"""Exercise 7: Check the age

This program crashes with a ValueError when someone types a word, or a number with a decimal
point, instead of a whole number. Change it so it checks the answer before converting it:

    Age: twelve
    Please type your age in digits, such as 12.

A whole number in digits still works as before:

    Age: 12
    Next year you'll be 13.

Use the string method isdigit to decide whether the answer is safe to convert.
"""

age = int(input("Age: "))
print(f"Next year you'll be {age + 1}.")
