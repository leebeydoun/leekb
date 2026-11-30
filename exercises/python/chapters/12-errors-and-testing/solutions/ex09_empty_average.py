"""Exercise 9: Empty average (solution)"""


def average(numbers):
    if len(numbers) == 0:
        return 0
    return sum(numbers) / len(numbers)


assert average([4, 6, 8]) == 6
assert average([7]) == 7
assert average([]) == 0
assert average([-2, 2]) == 0
print("All checks passed.")
