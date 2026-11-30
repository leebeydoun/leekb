BOOKS = [
    {"title": "Persuasion", "author": "Jane Austen", "pages": 249, "finished": True, "rating": 4},
    {"title": "Emma", "author": "Jane Austen", "pages": 474, "finished": True, "rating": 4},
    {"title": "Dracula", "author": "Bram Stoker", "pages": 418, "finished": False, "rating": 0},
    {"title": "Frankenstein", "author": "Mary Shelley", "pages": 280, "finished": True, "rating": 5},
]


def test_pages_read(load, expect):
    ex = load("ex05_report")
    expect(ex.pages_read(BOOKS), 1003, "pages_read on the sample books")
    expect(ex.pages_read([]), 0, "pages_read on an empty log")


def test_average_rating(load, expect):
    ex = load("ex05_report")
    # (4 + 4 + 5) / 3 is 4.333..., which rounds to 4.3
    expect(ex.average_rating(BOOKS), 4.3, "average_rating on the sample books")
    expect(ex.average_rating([BOOKS[2]]), 0.0, "average_rating with no finished books")


def test_pages_by_author(load, expect):
    ex = load("ex05_report")
    expect(ex.pages_by_author(BOOKS), {"Jane Austen": 723, "Mary Shelley": 280},
           "pages_by_author on the sample books")


def test_top_books(load, expect):
    ex = load("ex05_report")
    expect(ex.top_books(BOOKS, 2), ["Frankenstein", "Emma"], "top_books(books, 2)")
    expect(ex.top_books(BOOKS, 5), ["Frankenstein", "Emma", "Persuasion"], "top_books(books, 5)")
