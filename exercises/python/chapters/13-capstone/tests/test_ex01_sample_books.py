KEYS = ["title", "author", "pages", "finished", "rating"]


def test_the_sample_books_follow_the_plan(load):
    books = load("ex01_sample_books").books
    if len(books) < 3:
        raise AssertionError(f"books should hold at least 3 books, but it holds {len(books)}")
    for book in books:
        if sorted(book) != sorted(KEYS):
            raise AssertionError(
                f"each book should have exactly the keys {', '.join(KEYS)}, but one has "
                f"{', '.join(book)}"
            )
        if not isinstance(book["title"], str) or book["title"] == "":
            raise AssertionError(f"each title should be a string that isn't empty: {book}")
        if not isinstance(book["author"], str) or book["author"] == "":
            raise AssertionError(f"each author should be a string that isn't empty: {book}")
        if not isinstance(book["pages"], int) or book["pages"] < 1:
            raise AssertionError(f"pages should be a whole number of at least 1: {book}")
        if book["finished"] is True:
            if book["rating"] not in [1, 2, 3, 4, 5]:
                raise AssertionError(f"a finished book should have a rating from 1 to 5: {book}")
        elif book["finished"] is False:
            if book["rating"] != 0:
                raise AssertionError(f"an unfinished book should have a rating of 0: {book}")
        else:
            raise AssertionError(f"finished should be True or False: {book}")

    finished = [book for book in books if book["finished"]]
    if len(finished) == 0 or len(finished) == len(books):
        raise AssertionError("books should include at least one finished and one unfinished book")
    authors = [book["author"] for book in finished]
    if len(set(authors)) == len(authors):
        raise AssertionError("two of the finished books should be by the same author")
