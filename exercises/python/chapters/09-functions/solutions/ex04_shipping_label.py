"""Exercise 4: Shipping label (solution)"""


def label(name, street, town, country="UK"):
    """Print a shipping label, one line for each part of the address."""
    print(name)
    print(street)
    print(town)
    print(country)


label("Ada Lovelace", "12 Mill Lane", "Leeds")
label("Grace Hopper", "1 Harbour Road", "Arlington", country="USA")
