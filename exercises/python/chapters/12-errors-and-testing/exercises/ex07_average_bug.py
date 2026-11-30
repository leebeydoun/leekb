"""Exercise 7: Average bug (debugging exercise)

This program should print:

    Average: 7.5

It runs without an error, but it prints a different number. Add a print call inside the loop to
show the values it works with, find the bug, and fix it. Then remove the extra print call.
"""

scores = [6, 9, 8, 7]
total = 0
for i in range(1, len(scores)):
    total = total + scores[i]
average = total / len(scores)
print(f"Average: {average}")
