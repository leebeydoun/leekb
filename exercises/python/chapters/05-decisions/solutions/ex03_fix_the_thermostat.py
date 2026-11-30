"""Exercise 3: Fix the thermostat (solution)

The three mistakes, in the order Python reports them, were:

1. The if line had no colon at the end, so Python reported SyntaxError: expected ':'.
2. The line after else wasn't indented, so else had no block. Python reported an IndentationError.
3. print("Done.") was indented, so it belonged to the else block and only ran when the heating
   was off. Python can't spot this one, because the program is valid. It came to light when 17
   printed "Heating on." without "Done.".
"""

temperature = int(input("Room temperature: "))
if temperature < 19:
    print("Heating on.")
else:
    print("Heating off.")
print("Done.")
