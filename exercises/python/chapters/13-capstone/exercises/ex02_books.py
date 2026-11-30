"""Exercise 2: Book records

This is stage 1 of the reading log: the book records and the rules every book follows. Later
stages import this file, so finish it before you start them.

make_book and describe_book are done. Write the other four functions. Each one says what it does
in the string under its def line. When a function finds a problem, it raises ValueError with one
of these messages, and doesn't print anything:

check_book(book) raises ValueError when the book breaks a rule:
    "the book has no title" (or author, pages, finished, rating) for a missing key
    "a book needs a title" if the title is ""
    "a book needs an author" if the author is ""
    "a book needs at least 1 page" if pages is less than 1
    "a finished book needs a rating from 1 to 5"
    "an unfinished book can't have a rating" if its rating isn't 0

finish_book(book, rating) changes the book to finished with that rating. A rating outside 1 to 5
raises ValueError("the rating must be from 1 to 5") and leaves the book as it was.

find_book(books, title) returns the book with that title. Capitals and spaces at either end of
title don't matter, so "  small island" finds "Small Island". If there's no such book, it raises
ValueError(f"there's no book called {title}").

add_book(books, book) appends the book to the list. If a book with the same title is already
there, ignoring capitals, it raises ValueError(f"there's already a book called {book['title']}")
and leaves the list as it was.

Run this file to try the functions on one book. The test checks each function on its own.
"""

FIELDS = ["title", "author", "pages", "finished", "rating"]


def check_book(book):
    """Raise ValueError if the book breaks one of the log's rules."""


def make_book(title, author, pages):
    """Return a new, unfinished book, or raise ValueError if it breaks a rule."""
    book = {
        "title": title.strip(),
        "author": author.strip(),
        "pages": pages,
        "finished": False,
        "rating": 0,
    }
    check_book(book)
    return book


def finish_book(book, rating):
    """Mark the book as finished with a rating from 1 to 5, or raise ValueError."""


def find_book(books, title):
    """Return the book with this title, ignoring capitals, or raise ValueError."""


def add_book(books, book):
    """Add the book to the list, or raise ValueError if its title is already there."""


def describe_book(book):
    """Return one line describing the book."""
    if book["finished"]:
        status = f"rated {book['rating']} out of 5"
    else:
        status = "not finished"
    return f"{book['title']} by {book['author']}, {book['pages']} pages, {status}"


# check the functions on one book when this file is run, but not when it's imported
if __name__ == "__main__":
    book = make_book("  Small Island ", "Andrea Levy", 530)
    print(describe_book(book))
    finish_book(book, 4)
    print(describe_book(book))
