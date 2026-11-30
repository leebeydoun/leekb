"""Exercise 8: Split a name

Fill in split_name(full_name). It should return two values: the first word of the name and the last
word. For "Ada King Lovelace" it returns "Ada" and "Lovelace".

The program below unpacks the two values into first and last, and should print:

    Lovelace, Ada
    Hopper, Grace
"""


def split_name(full_name):
    pass


for full_name in ["Ada King Lovelace", "Grace Hopper"]:
    first, last = split_name(full_name)
    print(f"{last}, {first}")
