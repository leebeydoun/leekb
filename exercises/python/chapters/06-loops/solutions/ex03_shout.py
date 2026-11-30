"""Exercise 3: Shout it back (solution)"""

# ask once before the loop, so the condition has a word to check the first time
word = input("Word (or stop): ")
while word != "stop":
    print(word.upper())
    word = input("Word (or stop): ")
print("Bye!")
