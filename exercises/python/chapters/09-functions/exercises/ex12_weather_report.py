"""Exercise 12: Weather report

Fill in three functions. Each one returns its answer and prints nothing.

- to_fahrenheit(celsius) returns the temperature in degrees Fahrenheit: multiply by 9, divide by 5,
  then add 32. Round the answer to a whole number with round().
- describe(celsius) returns "freezing" for 0 or below, "cold" below 10, "mild" below 20, and "warm"
  for 20 or more.
- report(day, celsius) returns one line of the report, such as "Mon: 12°C (54°F), mild". It calls
  the other two functions.

With all three working, the program prints:

    Mon: 12°C (54°F), mild
    Tue: -2°C (28°F), freezing
    Wed: 21°C (70°F), warm
"""


def to_fahrenheit(celsius):
    pass


def describe(celsius):
    pass


def report(day, celsius):
    pass


forecast = {"Mon": 12, "Tue": -2, "Wed": 21}
for day, celsius in forecast.items():
    print(report(day, celsius))
