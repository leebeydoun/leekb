BOOKS = [
    {"title": "Persuasion", "author": "Jane Austen", "pages": 249, "finished": True, "rating": 4},
    {"title": "Small Island", "author": "Andrea Levy", "pages": 530, "finished": True, "rating": 4},
    {"title": "Emma", "author": "Jane Austen", "pages": 474, "finished": False, "rating": 0},
]


def titles(books):
    if not isinstance(books, list):
        raise AssertionError(f"search_books should return a list of books, but it returned {books!r}")
    return [book["title"] for book in books]


def test_search_books(load, expect):
    ex = load("ex09_search_books")
    expect(titles(ex.search_books(BOOKS, " AUSTEN")), ["Persuasion", "Emma"],
           "the titles found by search_books(books, ' AUSTEN')")
    expect(titles(ex.search_books(BOOKS, "island")), ["Small Island"],
           "the titles found by search_books(books, 'island')")
    expect(titles(ex.search_books(BOOKS, "an")), ["Persuasion", "Small Island", "Emma"],
           "the titles found by search_books(books, 'an')")
    expect(ex.search_books(BOOKS, "Dracula"), [], "search_books(books, 'Dracula')")
