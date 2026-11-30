"""Exercise 5: Fix the calls (debugging exercise)

This program should print:

    Rex is a 4-year-old dog.
    Tibbles is a 2-year-old cat.
    Polly is a 30-year-old parrot.

Each of the three calls has a mistake. Fix the calls, not the function. Run the program after each
fix: one mistake stops the program before anything runs, one stops it partway, and one gives the
wrong output without any error.
"""


def describe_pet(name, animal, age):
    print(f"{name} is a {age}-year-old {animal}.")


describe_pet("dog", "Rex", 4)
describe_pet("Tibbles", "cat")
describe_pet(name="Polly", "parrot", 30)
