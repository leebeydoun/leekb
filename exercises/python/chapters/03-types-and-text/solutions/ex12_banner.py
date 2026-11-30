"""Exercise 12: Banner (solution)"""

word = "hello"

# The middle line is the word plus "| " and " |", so the border needs len(word) + 2 dashes.
border = "+" + "-" * (len(word) + 2) + "+"
print(border)
print("| " + word.upper() + " |")
print(border)
