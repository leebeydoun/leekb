"""Exercise 15: Class report (solution)"""

scores = {}
answer = input("Result: ")
while answer != "":
    name, score = answer.split()
    scores[name] = int(score)
    answer = input("Result: ")

# sorted on a dictionary gives its keys in order
for name in sorted(scores):
    print(f"{name}: {scores[name]}")

# len counts the keys, one for each student
average = sum(scores.values()) / len(scores)
print(f"Average: {round(average, 1)}")

best = ""
for name, score in scores.items():
    if best == "" or score > scores[best]:
        best = name
print(f"Best: {best} ({scores[best]})")
