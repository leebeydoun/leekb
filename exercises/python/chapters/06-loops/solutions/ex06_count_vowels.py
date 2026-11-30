"""Exercise 6: Count the vowels (solution)"""

sentence = input("Type a sentence: ").lower()
vowels = 0
for letter in sentence:
    if letter == "a" or letter == "e" or letter == "i" or letter == "o" or letter == "u":
        vowels += 1
print(f"That has {vowels} vowels.")
