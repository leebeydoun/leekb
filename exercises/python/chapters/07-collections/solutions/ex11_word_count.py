"""Exercise 11: Word count (solution)"""

sentence = input("Sentence: ")

counts = {}
for word in sentence.lower().split():
    if word in counts:
        counts[word] = counts[word] + 1
    else:
        counts[word] = 1

# a dictionary keeps its keys in the order they were added
for word, count in counts.items():
    print(f"{word}: {count}")
