"""Exercise 11: Word statistics

Fill in three functions. Each one returns its answer and prints nothing.

- word_count(text) returns how many words text has. Words are separated by spaces.
- longest_word(text) returns the longest word in text. If two words are equally long, it returns
  the first of them. If text has no words, it returns the empty string "".
- summary(text) returns a string such as "4 words, longest: banana". It calls the other two
  functions to get the numbers.

The checks at the bottom should each print True. Add one check of your own for summary("").
"""


def word_count(text):
    pass


def longest_word(text):
    pass


def summary(text):
    pass


print(word_count("the cat sat") == 3)
print(word_count("") == 0)
print(longest_word("a banana and a pear") == "banana")
print(longest_word("big red box") == "big")
print(longest_word("") == "")
print(summary("an apple and a banana") == "5 words, longest: banana")
