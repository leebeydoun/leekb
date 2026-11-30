"""Exercise 7: Score summary (solution)"""

answer = input("Scores: ")

# split gives a list of strings, so convert each one before doing arithmetic
scores = []
for piece in answer.split():
    scores.append(int(piece))

print(f"Highest: {max(scores)}")
print(f"Lowest: {min(scores)}")
print(f"Average: {round(sum(scores) / len(scores), 1)}")
