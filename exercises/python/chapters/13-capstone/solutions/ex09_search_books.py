"""Exercise 9: Searching the log (solution)"""


def search_books(books, text):
    """Return the books whose title or author contains text, ignoring capitals."""
    text = text.strip().lower()
    return [
        book
        for book in books
        if text in book["title"].lower() or text in book["author"].lower()
    ]


if __name__ == "__main__":
    books = [
        {"title": "Emma", "author": "Jane Austen", "pages": 474, "finished": True, "rating": 3},
        {"title": "Dracula", "author": "Bram Stoker", "pages": 418, "finished": False, "rating": 0},
    ]
    for book in search_books(books, "AUSTEN"):
        print(book["title"])
