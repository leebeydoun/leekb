"""Exercise 7: Average bug (solution)"""

scores = [6, 9, 8, 7]
total = 0
# range(1, ...) started at position 1 and missed the first score
for i in range(len(scores)):
    total = total + scores[i]
average = total / len(scores)
print(f"Average: {average}")
