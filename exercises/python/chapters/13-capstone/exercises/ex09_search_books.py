"""Exercise 9: Searching the log

Requirement: the user can search the log for some text and see every book whose title or author
contains it. Capitals don't matter, and neither do spaces at either end of the text.

Write search_books(books, text), which returns a list of the matching books, in their order in the
log. For example, searching for " AUSTEN" finds both books by Jane Austen, and searching for
"island" finds Small Island.

Run this file to search two sample books.
"""


def search_books(books, text):
    """Return the books whose title or author contains text, ignoring capitals."""


if __name__ == "__main__":
    books = [
        {"title": "Emma", "author": "Jane Austen", "pages": 474, "finished": True, "rating": 3},
        {"title": "Dracula", "author": "Bram Stoker", "pages": 418, "finished": False, "rating": 0},
    ]
    for book in search_books(books, "AUSTEN"):
        print(book["title"])
