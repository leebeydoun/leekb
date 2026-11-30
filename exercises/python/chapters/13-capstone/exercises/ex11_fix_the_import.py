"""Exercise 11: Fix the import (debugging exercise)

This program checks old-list.csv before an import. It should print:

    Persuasion: 249 pages, rated 4
    Emma: 474 pages, not finished
    The Hobbit: 310 pages, rated 5
    line 5 skipped: pages must be a whole number
    line 6 skipped: the rating must be from 1 to 5
    3 books read, 2 rows skipped

It has three bugs. One stops it with an error, and two make it print the wrong thing. Run it from
inside the exercises folder, compare what it prints with the lines above, and fix one bug at a
time. The header of the CSV file is line 1.
"""

import csv

read = 0
skipped = 0
line = 1  # the header is line 1
with open("old-list.csv", encoding="utf-8", newline="") as file:
    for row in csv.DictReader(file):
        try:
            pages = int(row["pages"])
        except ValueError:
            print(f"line {line} skipped: pages must be a whole number")
            skipped += 1
            continue
        rating = int(row["rating"])
        if row["rating"] == "":
            print(f"{row['title']}: {pages} pages, not finished")
        elif rating >= 1 or rating <= 5:
            print(f"{row['title']}: {pages} pages, rated {rating}")
        else:
            print(f"line {line} skipped: the rating must be from 1 to 5")
            skipped += 1
            continue
        read += 1
        line += 1

print(f"{read} books read, {skipped} rows skipped")
