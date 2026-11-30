"""Exercise 9: Tidy the conditions

This program works: it says whether a room temperature from 18 to 24 degrees is comfortable. But
it takes eleven lines to do it. Rewrite it so that:

- comfortable is set in one line, from a chained comparison
- the second if statement becomes one if with an else
- nothing is compared with True or False

The output must stay the same:

    Temperature: 21
    Comfortable.

and, for any temperature below 18 or above 24:

    Temperature: 25
    Not comfortable.
"""

temperature = int(input("Temperature: "))
if temperature >= 18:
    if temperature <= 24:
        comfortable = True
    else:
        comfortable = False
else:
    comfortable = False
if comfortable == True:
    print("Comfortable.")
if comfortable == False:
    print("Not comfortable.")
