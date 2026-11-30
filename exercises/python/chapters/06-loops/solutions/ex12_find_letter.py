"""Exercise 12: Find a letter (solution)"""

word = input("Word: ")
wanted = input("Letter: ")
position = 0
for letter in word:
    position += 1
    if letter == wanted:
        print(f"The first {wanted} is letter {position}.")
        break
else:
    print(f"There's no {wanted} in {word}.")
