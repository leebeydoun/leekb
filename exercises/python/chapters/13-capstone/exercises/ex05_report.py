"""Exercise 5: The report

This is stage 4 of the reading log: the numbers in the report. This file imports nothing, and none
of its functions print. Each one takes the list of books and returns a value.

finished_books and report_lines are done. Write the other four functions:

pages_read(books) returns the total pages of the finished books.

average_rating(books) returns the average rating of the finished books, rounded to 1 decimal
place. With no finished books, it returns 0.0 instead of dividing by zero.

pages_by_author(books) returns a dictionary from each author of a finished book to the total
pages of their finished books, such as {"Jane Austen": 723, "Mary Shelley": 280}.

top_books(books, count) returns a list of the titles of the finished books with the highest
ratings, best first and at most count of them. Books with the same rating are in alphabetical
order of title.

Run this file to see the report for two sample books.
"""


def finished_books(books):
    """Return a list of the finished books."""
    return [book for book in books if book["finished"]]


def pages_read(books):
    """Return the total number of pages in the finished books."""


def average_rating(books):
    """Return the average rating of the finished books, to 1 decimal place.

    With no finished books, return 0.0.
    """


def pages_by_author(books):
    """Return a dictionary from each author to the pages of their finished books."""


def top_books(books, count):
    """Return the titles of the highest-rated finished books, best first, at most count of them.

    Books with the same rating are in alphabetical order.
    """


def report_lines(books):
    """Return the lines of the report as a list of strings."""
    lines = [
        f"Books in the log: {len(books)}",
        f"Finished: {len(finished_books(books))}",
        f"Pages read: {pages_read(books)}",
    ]
    if len(finished_books(books)) == 0:
        lines.append("Average rating: no finished books yet")
    else:
        lines.append(f"Average rating: {average_rating(books)} out of 5")
    totals = pages_by_author(books)
    lines.append("Pages by author:")
    for author in sorted(totals):
        lines.append(f"  {author}: {totals[author]}")
    lines.append("Top books:")
    for title in top_books(books, 3):
        lines.append(f"  {title}")
    return lines


if __name__ == "__main__":
    sample = [
        {"title": "Emma", "author": "Jane Austen", "pages": 474, "finished": True, "rating": 3},
        {"title": "Dracula", "author": "Bram Stoker", "pages": 418, "finished": False, "rating": 0},
    ]
    for line in report_lines(sample):
        print(line)
