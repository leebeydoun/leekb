"""Exercise 5: Class marks (solution)"""

import csv

total = 0
count = 0
best_name = ""
best_mark = 0
with open("marks.csv", newline="", encoding="utf-8") as file:
    for row in csv.DictReader(file):
        # every field is a string, so convert the mark once
        mark = int(row["mark"])
        print(f"{row['name']}: {mark}")
        total += mark
        count += 1
        if mark > best_mark:
            best_name = row["name"]
            best_mark = mark

print(f"Highest: {best_name} with {best_mark}")
print(f"Average: {total / count:.1f}")
