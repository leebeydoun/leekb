"""Exercise 5: Palindromes (solution)"""

word = input("Word: ")
letters = word.lower()
# a step of -1 takes the letters from the last one back to the first
if letters == letters[::-1]:
    print(f"{word} is a palindrome")
else:
    print(f"{word} is not a palindrome")
