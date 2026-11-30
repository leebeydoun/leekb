"""Exercise 10: Phone book (solution)"""

numbers = {
    "Ada": "07700 900123",
    "Ben": "07700 900456",
    "Cleo": "07700 900789",
}

name = input("Name: ")
while name != "":
    # checking with in first avoids a KeyError for a missing name
    if name in numbers:
        print(numbers[name])
    else:
        print(f"No number for {name}")
    name = input("Name: ")
