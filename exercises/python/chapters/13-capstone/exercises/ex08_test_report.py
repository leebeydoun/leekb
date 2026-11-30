"""Exercise 8: Testing the report

Write pytest tests for the functions in your ex05_report.py. One test is done. Add tests that
check:

- average_rating uses only the finished books
- average_rating gives 0.0 when no book is finished
- pages_by_author adds up the pages of two books by the same author
- top_books puts the best book first, puts books with the same rating in alphabetical order, and
  gives at most count titles

Run your tests from inside the exercises folder:

    uv run pytest ex08_test_report.py

This file's name doesn't start with test_, so pytest runs it only when you give its name, as
above.

The checker runs your tests on a working copy of the report, where they must all pass. Then it
plants a bug in the copy, one bug at a time, and runs them again. At least one test must fail for
each bug.
"""

from ex05_report import average_rating, pages_by_author, pages_read, top_books

# Three finished books, two of them by the same author with the same rating, and one
# unfinished book.
BOOKS = [
    {"title": "Persuasion", "author": "Jane Austen", "pages": 249, "finished": True, "rating": 4},
    {"title": "Emma", "author": "Jane Austen", "pages": 474, "finished": True, "rating": 4},
    {"title": "Dracula", "author": "Bram Stoker", "pages": 418, "finished": False, "rating": 0},
    {"title": "Beloved", "author": "Toni Morrison", "pages": 324, "finished": True, "rating": 5},
]


def test_pages_read_counts_only_finished_books():
    assert pages_read(BOOKS) == 249 + 474 + 324


# Write your tests below this line.
