"""Exercise 9: Books to JSON

The file books.csv beside this one has the columns title, author and pages. Read it and save the
same books to books.json as a list of objects, one per book, with the same keys, and with pages
stored as a number rather than a string. Use indent=2. The start of books.json should look like
this:

    [
      {
        "title": "Middlemarch",
        "author": "George Eliot",
        "pages": 880
      },

Then print how many books it saved and their total number of pages:

    Books: 3, pages: 1772

Run it from this folder: cd into chapters/11-files/exercises, then run uv run ex09_books_to_json.py.
"""

import csv
import json

# Write your program below this line.
