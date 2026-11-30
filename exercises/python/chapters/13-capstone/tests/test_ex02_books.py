def refuses(function, args, what):
    """Fail unless function(*args) raises ValueError."""
    try:
        function(*args)
    except ValueError:
        return
    except Exception as error:
        raise AssertionError(
            f"{what} should raise ValueError, but it raised {type(error).__name__}: {error}"
        ) from None
    raise AssertionError(f"{what} should raise ValueError, but it didn't")


def accepts(function, args, what):
    """Fail if function(*args) raises an error."""
    try:
        function(*args)
    except Exception as error:
        raise AssertionError(
            f"{what} should work, but it raised {type(error).__name__}: {error}"
        ) from None


def emma():
    return {"title": "Emma", "author": "Jane Austen", "pages": 474, "finished": False, "rating": 0}


def test_check_book_accepts_good_books(load):
    ex = load("ex02_books")
    accepts(ex.check_book, [emma()], "check_book on an unfinished book with rating 0")
    finished = emma()
    finished["finished"] = True
    finished["rating"] = 5
    accepts(ex.check_book, [finished], "check_book on a finished book rated 5")


def test_check_book_refuses_books_that_break_a_rule(load):
    ex = load("ex02_books")
    missing = emma()
    del missing["rating"]
    refuses(ex.check_book, [missing], "check_book on a book with no rating key")
    for key, value, what in [
        ("title", "", "an empty title"),
        ("author", "", "an empty author"),
        ("pages", 0, "0 pages"),
        ("rating", 3, "an unfinished book with rating 3"),
    ]:
        book = emma()
        book[key] = value
        refuses(ex.check_book, [book], f"check_book on {what}")
    for rating in [0, 6]:
        book = emma()
        book["finished"] = True
        book["rating"] = rating
        refuses(ex.check_book, [book], f"check_book on a finished book rated {rating}")


def test_make_book_tidies_and_checks(load, expect):
    ex = load("ex02_books")
    expect(ex.make_book(" Emma ", "Jane Austen ", 474), emma(), "make_book(' Emma ', 'Jane Austen ', 474)")
    refuses(ex.make_book, ["  ", "Jane Austen", 474], "make_book with a title of spaces")


def test_finish_book(load, expect):
    ex = load("ex02_books")
    book = emma()
    ex.finish_book(book, 4)
    finished = emma()
    finished["finished"] = True
    finished["rating"] = 4
    expect(book, finished, "the book after finish_book(book, 4)")
    for rating in [0, 6]:
        book = emma()
        refuses(ex.finish_book, [book, rating], f"finish_book(book, {rating})")
        expect(book, emma(), f"the book after finish_book(book, {rating})")


def test_find_book(load, expect):
    ex = load("ex02_books")
    books = [emma(), {"title": "Small Island", "author": "Andrea Levy", "pages": 530,
                      "finished": False, "rating": 0}]
    expect(ex.find_book(books, "  small island"), books[1], "find_book(books, '  small island')")
    refuses(ex.find_book, [books, "Dracula"], "find_book(books, 'Dracula')")


def test_add_book(load, expect):
    ex = load("ex02_books")
    books = [emma()]
    island = {"title": "Small Island", "author": "Andrea Levy", "pages": 530, "finished": False,
              "rating": 0}
    ex.add_book(books, island)
    expect([book["title"] for book in books], ["Emma", "Small Island"],
           "the titles in the list after adding Small Island")
    again = emma()
    again["title"] = "EMMA"
    refuses(ex.add_book, [books, again], "add_book with a second book called EMMA")
    expect(len(books), 2, "the number of books after refusing EMMA")
