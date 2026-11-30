"""Exercise 3: Saving and loading

This is stage 2 of the reading log: keeping the books in a JSON file between runs. It imports
check_book from your ex02_books.py, so finish exercise 2 first.

Write the two functions:

load_books(path) reads the JSON file at path and returns its list of books. If there's no file at
path, it returns an empty list, because the first time the program runs there's no log yet. It
checks every book it loads with check_book, so a book that breaks a rule raises ValueError. A file
that isn't valid JSON raises ValueError too: json.load does that for you.

save_books(books, path) writes the list of books to path as JSON, replacing what was there. Pass
indent=2 to json.dump, so the file is easy to read.

Run this file from inside the exercises folder, where books.json is, to load the sample log.
"""

import json

from ex02_books import check_book


def load_books(path):
    """Return the books saved at path, or an empty list if there's no file there yet.

    Raise ValueError if the file isn't valid JSON or a book in it breaks a rule.
    """


def save_books(books, path):
    """Write the books to path as JSON, replacing what was there."""


if __name__ == "__main__":
    print(load_books("books.json"))
