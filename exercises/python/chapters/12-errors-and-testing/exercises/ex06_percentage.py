"""Exercise 6: Percentage

percentage(marks, out_of) gives a test score as a percentage, so percentage(18, 20) gives 90.0.

It gives nonsense for some arguments. Make it raise ValueError, with a message saying what was
wrong, when:

- marks is less than 0
- marks is more than out_of
- out_of is 0 or less

For every other pair of numbers it should return the percentage as it does now.
"""


def percentage(marks, out_of):
    return marks / out_of * 100


print(percentage(18, 20))
