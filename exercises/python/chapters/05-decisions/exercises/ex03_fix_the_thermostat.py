"""Exercise 3: Fix the thermostat (debugging exercise)

This program should ask for the room temperature and switch the heating on below 19 degrees:

    Room temperature: 17
    Heating on.
    Done.

At 19 degrees or above it should print "Heating off." instead, then "Done.". The word "Done."
is printed every time, whatever the temperature.

The program has three mistakes. Run it, read the error message, fix the line it points to, and
repeat. Once it runs, try 17, 19 and 25 to check the last mistake is gone too.
"""

temperature = int(input("Room temperature: "))
if temperature < 19
    print("Heating on.")
else:
print("Heating off.")
    print("Done.")
