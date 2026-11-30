"""Exercise 8: Split a name (solution)"""


def split_name(full_name):
    """Return the first and last words of a name."""
    words = full_name.split()
    # two values after return are given back together, as a tuple
    return words[0], words[-1]


for full_name in ["Ada King Lovelace", "Grace Hopper"]:
    first, last = split_name(full_name)
    print(f"{last}, {first}")
