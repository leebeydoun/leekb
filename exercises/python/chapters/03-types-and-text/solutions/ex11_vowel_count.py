"""Exercise 11: Count the vowels (solution)"""

sentence = "An Owl Is Under The Old Elm"

# count matches capital and small letters separately, so make every letter small first.
small = sentence.lower()
vowels = small.count("a") + small.count("e") + small.count("i") + small.count("o") + small.count("u")
print(vowels)
