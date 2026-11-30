"""Exercise 4: Fix the doubling (debugging exercise)

This program should double a whole number. If the user types 21, the whole run should look like
this:

    Pick a whole number: 21
    Twice that is 42

Instead it prints Twice that is 2121. Run it, work out why, and fix it.
"""

number = input("Pick a whole number: ")
print("Twice that is", number * 2)
