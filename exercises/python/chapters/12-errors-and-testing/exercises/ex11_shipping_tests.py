"""Exercise 11: Shipping tests

shipping_cost(weight) gives the cost in pounds of posting a parcel that weighs weight kg:

- £4 for a parcel up to and including 2 kg
- £8 for a parcel over 2 kg, up to and including 10 kg
- £15 for a parcel over 10 kg

It raises ValueError for a weight of 0 or less. The function is correct, so leave it as it is.

Write test functions below it, each with a name starting test_, and include one that uses
pytest.raises. Run them from inside this folder:

    cd chapters/12-errors-and-testing/exercises
    uv run pytest ex11_shipping_tests.py

The checker runs your tests against this function, which must pass all of them, and then against
four versions with a bug. Each buggy version must fail at least one of your tests.
"""

import pytest


def shipping_cost(weight):
    if weight <= 0:
        raise ValueError(f"weight must be more than 0, not {weight}")
    if weight <= 2:
        return 4
    if weight <= 10:
        return 8
    return 15


# Write your test functions below this line.
