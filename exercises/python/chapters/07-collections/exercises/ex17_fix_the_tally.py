"""Exercise 17: Fix the tally (debugging exercise)

This program counts votes for colours, typed on one line with spaces between them. Typing
"red blue red green red blue" should give:

    Votes: red blue red green red blue
    blue: 2
    green: 1
    red: 3

It has three mistakes. Run it with that answer, read what it prints or the error message, and fix
one mistake at a time.
"""

votes = input("Votes: ").split(",")

counts = {}
for vote in votes:
    if vote in counts:
        counts[vote] = 1
    else:
        counts[vote] = 1

for colour, count in sorted(counts):
    print(f"{colour}: {count}")
