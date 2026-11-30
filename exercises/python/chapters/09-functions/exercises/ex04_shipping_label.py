"""Exercise 4: Shipping label

The label function prints a name and address. Change it so it also prints a country:

1. Add a fourth parameter, country, with "UK" as its default value. Print it on a line of its own,
   after the town.
2. Below the first call, add a second call that prints this label. Give the country as a keyword
   argument:

    Grace Hopper
    1 Harbour Road
    Arlington
    USA

When you've finished, the program should print the first label with UK under Leeds, then the second
label.
"""


def label(name, street, town):
    print(name)
    print(street)
    print(town)


label("Ada Lovelace", "12 Mill Lane", "Leeds")
