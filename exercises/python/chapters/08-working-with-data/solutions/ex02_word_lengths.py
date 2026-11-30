"""Exercise 2: Word lengths (solution)"""

sentence = input("Sentence: ")

# each word is lowercased before it becomes a key, so "The" and "the" give one key
lengths = {word.lower(): len(word) for word in sentence.split() if len(word) >= 3}
print(lengths)

sizes = {length for length in lengths.values()}
print(sorted(sizes))
