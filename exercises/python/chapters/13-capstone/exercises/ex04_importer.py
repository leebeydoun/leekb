"""Exercise 4: Importing a CSV file

This is stage 3 of the reading log: reading books from a CSV file with the columns title, author,
pages and rating. An empty rating means the book isn't finished. It imports make_book and
finish_book from your ex02_books.py, so finish exercise 2 first.

whole_number is done. Write the other two functions:

book_from_row(row) takes one row from csv.DictReader, a dictionary such as
{"title": "Emma", "author": "Jane Austen", "pages": "474", "rating": ""}, and returns a book. Use
whole_number to turn pages and the rating into numbers, make_book to make the book, and
finish_book if the rating isn't empty. Any problem raises ValueError.

read_csv(path) reads every row of the CSV file at path and returns two lists: the books from the
good rows, and a message for each bad row, such as "line 5: pages must be a whole number, not
'lots'". The header is line 1, so the first row of books is line 2. A bad row is left out, and the
rest of the file is still read.

Run this file from inside the exercises folder, where old-list.csv is, to try it.
"""

import csv

from ex02_books import finish_book, make_book


def whole_number(text, what):
    """Turn text into a whole number, or raise ValueError saying what it was for."""
    try:
        return int(text)
    except ValueError:
        raise ValueError(f"{what} must be a whole number, not '{text}'")


def book_from_row(row):
    """Turn one row of the CSV file into a book, or raise ValueError."""


def read_csv(path):
    """Return the books in a CSV file, and a list of problems with the rows that were left out."""


if __name__ == "__main__":
    print(read_csv("old-list.csv"))
