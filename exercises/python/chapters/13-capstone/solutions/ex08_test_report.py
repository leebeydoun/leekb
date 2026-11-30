"""Exercise 8: Testing the report (solution)"""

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


def test_average_rating_uses_only_finished_books():
    # (4 + 4 + 5) / 3 rounds to 4.3; counting Dracula's 0 would give 3.2
    assert average_rating(BOOKS) == 4.3


def test_average_rating_with_no_finished_books():
    unfinished = [BOOKS[2]]
    assert average_rating(unfinished) == 0.0


def test_pages_by_author_adds_up_each_author():
    assert pages_by_author(BOOKS) == {"Jane Austen": 249 + 474, "Toni Morrison": 324}


def test_top_books_puts_the_best_first_and_stops_at_count():
    assert top_books(BOOKS, 2) == ["Beloved", "Emma"]


def test_top_books_with_a_large_count_gives_every_finished_book():
    assert top_books(BOOKS, 10) == ["Beloved", "Emma", "Persuasion"]
