"""Exercise 2: Temperature module (solution)"""


def to_fahrenheit(celsius):
    """Return a Celsius temperature in Fahrenheit."""
    return celsius * 9 / 5 + 32


def to_celsius(fahrenheit):
    """Return a Fahrenheit temperature in Celsius."""
    return (fahrenheit - 32) * 5 / 9


# these checks run when you run this file, but not when another program imports it
if __name__ == "__main__":
    print(to_fahrenheit(100))
    print(to_celsius(212))
    print(to_fahrenheit(-40))
