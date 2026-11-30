"""Exercise 4: Fix the scores (solution)"""

scores = [12, 7, 30]
with open("scores.txt", "w", encoding="utf-8") as file:
    for score in scores:
        # write takes a string and doesn't end the line
        file.write(f"{score}\n")

total = 0
# no mode means "r", for reading
with open("scores.txt", encoding="utf-8") as file:
    for line in file:
        total += int(line.strip())
print(f"Total: {total}")
