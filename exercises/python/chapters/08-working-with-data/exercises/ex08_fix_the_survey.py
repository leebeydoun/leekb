"""Exercise 8: Fix the survey (debugging exercise)

This program counts the answers to "What's your favourite colour?". It should treat capital and
small letters as the same, and print each colour with its count, most popular first, with ties in
alphabetical order:

    red: 3
    blue: 2
    green: 2

It has three mistakes. Run it, fix the mistake the error message points to, and repeat. Once it
runs, compare its output with the lines above to find the other two.
"""

answers = ["Red", "blue", "red", "green", "Blue", "RED", "green"]

counts = {}
for answer in answers:
    counts[answer] += 1

pairs = sorted([(count, colour) for colour, count in counts.items()], reverse=True)
for count, colour in pairs:
    print(f"{colour}: {count}")
