"""Exercise 13: Password checker

Fill in three functions. Each one returns its answer and prints nothing.

- has_digit(text) returns True if text contains at least one digit, and False otherwise. For a
  one-character string char, char.isdigit() gives True when char is a digit.
- has_capital(text) returns True if text contains at least one capital letter. For a
  one-character string char, char.isupper() gives True when char is a capital letter.
- problems(password, min_length=8) returns a list of what's wrong with the password, in this order:
  "too short" if it has fewer than min_length characters, "no digit", and "no capital letter". A
  strong password gives an empty list.

With all three working, the program prints:

    hello:
      - too short
      - no digit
      - no capital letter
    Sunflower:
      - no digit
    Sunflower42: strong
"""


def has_digit(text):
    pass


def has_capital(text):
    pass


def problems(password, min_length=8):
    pass


for password in ["hello", "Sunflower", "Sunflower42"]:
    found = problems(password)
    if found == []:
        print(f"{password}: strong")
    else:
        print(f"{password}:")
        for problem in found:
            print(f"  - {problem}")
