"""Exercise 11: Word statistics (solution)"""


def word_count(text):
    """Return the number of words in text."""
    return len(text.split())


def longest_word(text):
    """Return the longest word in text, or "" if it has no words."""
    longest = ""
    for word in text.split():
        # a word replaces the current longest only when it's strictly longer, so ties keep the first
        if len(word) > len(longest):
            longest = word
    return longest


def summary(text):
    """Return a one-line summary of text, such as "4 words, longest: banana"."""
    return f"{word_count(text)} words, longest: {longest_word(text)}"


print(word_count("the cat sat") == 3)
print(word_count("") == 0)
print(longest_word("a banana and a pear") == "banana")
print(longest_word("big red box") == "big")
print(longest_word("") == "")
print(summary("an apple and a banana") == "5 words, longest: banana")
print(summary("") == "0 words, longest: ")
