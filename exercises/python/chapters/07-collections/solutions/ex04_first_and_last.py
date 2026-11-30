"""Exercise 4: First and last letters (solution)"""

word = input("Word: ")
print(f"First letter: {word[0]}")
# -1 counts from the end, so it finds the last letter whatever the word's length
print(f"Last letter: {word[-1]}")
print(f"Middle: {word[1:-1]}")
