"""Exercise 9: Empty average

The average function passes its first two checks, then stops with an error on an edge case. Fix
the function, not the checks, so that every assert passes and the program prints:

    All checks passed.

An empty list should give an average of 0.
"""


def average(numbers):
    return sum(numbers) / len(numbers)


assert average([4, 6, 8]) == 6
assert average([7]) == 7
assert average([]) == 0
assert average([-2, 2]) == 0
print("All checks passed.")
