"""Exercise 11: Fix the import (solution)

The three bugs were:

1. int(row["rating"]) ran before the check for an empty rating, so Emma's empty rating crashed
   the program. The rating is now turned into a number only when it isn't empty.
2. The rating check used or, which is true for every number, so a rating of 7 got through. A
   rating must be at least 1 and at most 5.
3. line went up at the end of the loop, which continue skips, so skipped rows kept the same line
   number. It now goes up first, before anything can skip the rest of the loop.
"""

import csv

read = 0
skipped = 0
line = 1  # the header is line 1
with open("old-list.csv", encoding="utf-8", newline="") as file:
    for row in csv.DictReader(file):
        line += 1
        try:
            pages = int(row["pages"])
        except ValueError:
            print(f"line {line} skipped: pages must be a whole number")
            skipped += 1
            continue
        if row["rating"] == "":
            print(f"{row['title']}: {pages} pages, not finished")
        elif 1 <= int(row["rating"]) <= 5:
            print(f"{row['title']}: {pages} pages, rated {row['rating']}")
        else:
            print(f"line {line} skipped: the rating must be from 1 to 5")
            skipped += 1
            continue
        read += 1

print(f"{read} books read, {skipped} rows skipped")
