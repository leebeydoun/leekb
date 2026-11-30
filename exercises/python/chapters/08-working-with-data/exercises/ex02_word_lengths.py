"""Exercise 2: Word lengths

Ask for a sentence with the question "Sentence: ". Then use a dictionary comprehension to build a
dictionary that maps each word, in lowercase, to its number of letters. Leave out words shorter
than three letters. Print the dictionary.

Then use a set comprehension to make the set of different word lengths in the dictionary, and print
it in order with sorted(). For example, if someone types

    The fox and the dog ran to a den

the program should print:

    Sentence: The fox and the dog ran to a den
    {'the': 3, 'fox': 3, 'and': 3, 'dog': 3, 'ran': 3, 'den': 3}
    [3]
"""

sentence = input("Sentence: ")

# Write your two comprehensions below this line.
