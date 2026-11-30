"""Exercise 4: Importing a CSV file (solution)"""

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
    pages = whole_number(row["pages"], "pages")
    book = make_book(row["title"], row["author"], pages)
    # an empty rating means the book isn't finished yet
    if row["rating"].strip() != "":
        finish_book(book, whole_number(row["rating"], "the rating"))
    return book


def read_csv(path):
    """Return the books in a CSV file, and a list of problems with the rows that were left out."""
    books = []
    problems = []
    with open(path, encoding="utf-8", newline="") as file:
        line = 1  # the header is line 1
        for row in csv.DictReader(file):
            line += 1
            try:
                books.append(book_from_row(row))
            except ValueError as error:
                problems.append(f"line {line}: {error}")
    return books, problems


if __name__ == "__main__":
    print(read_csv("old-list.csv"))
