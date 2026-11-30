"""Exercise 17: Fix the tally (solution)

1. The votes have spaces between them, not commas, so split(",") gave a list holding the whole line
   as one string. split() with nothing in the brackets splits at the spaces.
2. A colour already in the dictionary had its count set back to 1 instead of going up by 1.
3. sorted(counts) gives a list of the keys alone. Unpacking the string "red" into two names failed
   with "too many values to unpack". Loop over the sorted keys, and look up each count.
"""

votes = input("Votes: ").split()

counts = {}
for vote in votes:
    if vote in counts:
        counts[vote] = counts[vote] + 1
    else:
        counts[vote] = 1

for colour in sorted(counts):
    print(f"{colour}: {counts[colour]}")
