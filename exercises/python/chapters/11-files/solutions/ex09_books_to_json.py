"""Exercise 9: Books to JSON (solution)"""

import csv
import json

books = []
total = 0
with open("books.csv", newline="", encoding="utf-8") as file:
    for row in csv.DictReader(file):
        # CSV fields are strings, so convert pages before saving it as a number
        pages = int(row["pages"])
        books.append({"title": row["title"], "author": row["author"], "pages": pages})
        total += pages

with open("books.json", "w", encoding="utf-8") as file:
    json.dump(books, file, indent=2)

print(f"Books: {len(books)}, pages: {total}")
