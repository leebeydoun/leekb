"""Exercise 5: Fix the calls (solution)"""


def describe_pet(name, animal, age):
    print(f"{name} is a {age}-year-old {animal}.")


# positional arguments fill the parameters in order: name, then animal, then age
describe_pet("Rex", "dog", 4)
describe_pet("Tibbles", "cat", 2)
describe_pet(name="Polly", animal="parrot", age=30)
