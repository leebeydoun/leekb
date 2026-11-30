"""Exercise 5: Word count (solution)"""

text = input("Text: ")

counts = {}
for word in text.lower().split():
    counts[word] = counts.get(word, 0) + 1

for word in sorted(counts):
    print(f"{word}: {counts[word]}")
