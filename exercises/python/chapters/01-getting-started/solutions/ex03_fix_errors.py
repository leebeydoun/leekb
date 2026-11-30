"""Exercise 3: Fix the errors (solution)

In the exercise file the program starts on line 13, after the task. The three mistakes, in the order
Python reports them, were:

1. Line 13 had no closing quotation mark, so Python couldn't tell where the text ended.
2. Line 15 had no closing bracket, so the instruction never ended. Python checks the whole file
   before running it, so this was reported before the mistake on line 14.
3. Line 14 spelled print with a capital P. Python treats Print and print as different names, and
   it only knows print. This is only found while the program runs, so it was reported last.
"""

print("Tickets: 2")
print("Seats: 14 and 15")
print("Enjoy the show!")
