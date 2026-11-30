"""Exercise 2: Book records (solution)"""

FIELDS = ["title", "author", "pages", "finished", "rating"]


def check_book(book):
    """Raise ValueError if the book breaks one of the log's rules."""
    for field in FIELDS:
        if field not in book:
            raise ValueError(f"the book has no {field}")
    if book["title"] == "":
        raise ValueError("a book needs a title")
    if book["author"] == "":
        raise ValueError("a book needs an author")
    if book["pages"] < 1:
        raise ValueError("a book needs at least 1 page")
    if book["finished"] and not 1 <= book["rating"] <= 5:
        raise ValueError("a finished book needs a rating from 1 to 5")
    if not book["finished"] and book["rating"] != 0:
        raise ValueError("an unfinished book can't have a rating")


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
    if not 1 <= rating <= 5:
        raise ValueError("the rating must be from 1 to 5")
    book["finished"] = True
    book["rating"] = rating


def find_book(books, title):
    """Return the book with this title, ignoring capitals, or raise ValueError."""
    for book in books:
        if book["title"].lower() == title.strip().lower():
            return book
    raise ValueError(f"there's no book called {title}")


def add_book(books, book):
    """Add the book to the list, or raise ValueError if its title is already there."""
    for other in books:
        if other["title"].lower() == book["title"].lower():
            raise ValueError(f"there's already a book called {book['title']}")
    books.append(book)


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
