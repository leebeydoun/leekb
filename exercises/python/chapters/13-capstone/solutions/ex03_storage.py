"""Exercise 3: Saving and loading (solution)"""

import json

from ex02_books import check_book


def load_books(path):
    """Return the books saved at path, or an empty list if there's no file there yet.

    Raise ValueError if the file isn't valid JSON or a book in it breaks a rule.
    """
    try:
        with open(path, encoding="utf-8") as file:
            books = json.load(file)
    except FileNotFoundError:
        # the first time the program runs, there's no log yet
        return []
    for book in books:
        check_book(book)
    return books


def save_books(books, path):
    """Write the books to path as JSON, replacing what was there."""
    with open(path, "w", encoding="utf-8") as file:
        json.dump(books, file, indent=2)


if __name__ == "__main__":
    print(load_books("books.json"))
