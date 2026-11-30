"""Exercise 4: Fix the scores (debugging exercise)

This program should save the three scores to scores.txt, one per line, like this:

    12
    7
    30

Then it should read them back from the file and print:

    Total: 49

It has three mistakes. Run it, read each error message, fix the line it points to, and repeat. Then
open scores.txt to check it holds one score per line. Run it from this folder: cd into
chapters/11-files/exercises, then run uv run ex04_fix_scores.py.
"""

scores = [12, 7, 30]
with open("scores.txt", "w", encoding="utf-8") as file:
    for score in scores:
        file.write(score)

total = 0
with open("scores.txt", "w", encoding="utf-8") as file:
    for line in file:
        total += line
print(f"Total: {total}")
