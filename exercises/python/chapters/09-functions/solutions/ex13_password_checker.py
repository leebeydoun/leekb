"""Exercise 13: Password checker (solution)"""


def has_digit(text):
    """Return True if text contains a digit."""
    for char in text:
        if char.isdigit():
            # returning here ends the loop as well as the function
            return True
    return False


def has_capital(text):
    """Return True if text contains a capital letter."""
    for char in text:
        if char.isupper():
            return True
    return False


def problems(password, min_length=8):
    """Return a list of the ways the password is weak."""
    found = []
    if len(password) < min_length:
        found.append("too short")
    if not has_digit(password):
        found.append("no digit")
    if not has_capital(password):
        found.append("no capital letter")
    return found


for password in ["hello", "Sunflower", "Sunflower42"]:
    found = problems(password)
    if found == []:
        print(f"{password}: strong")
    else:
        print(f"{password}:")
        for problem in found:
            print(f"  - {problem}")
