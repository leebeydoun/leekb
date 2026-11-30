"""Exercise 12: Weather report (solution)"""


def to_fahrenheit(celsius):
    """Return the temperature in degrees Fahrenheit, rounded to a whole number."""
    return round(celsius * 9 / 5 + 32)


def describe(celsius):
    """Return a word for how warm a temperature in degrees Celsius feels."""
    if celsius <= 0:
        return "freezing"
    if celsius < 10:
        return "cold"
    if celsius < 20:
        return "mild"
    return "warm"


def report(day, celsius):
    """Return one line of the weather report for a day."""
    return f"{day}: {celsius}°C ({to_fahrenheit(celsius)}°F), {describe(celsius)}"


forecast = {"Mon": 12, "Tue": -2, "Wed": 21}
for day, celsius in forecast.items():
    print(report(day, celsius))
