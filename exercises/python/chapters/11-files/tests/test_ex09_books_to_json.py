import json


def saved_books(result):
    path = result.folder / "books.json"
    if not path.exists():
        raise AssertionError("your program should create books.json, but it doesn't")
    return json.loads(path.read_text(encoding="utf-8"))


def test_saves_the_books(run, expect):
    result = run("ex09_books_to_json")
    result.should_print("Books: 3, pages: 1772")
    expect(
        saved_books(result),
        [
            {"title": "Middlemarch", "author": "George Eliot", "pages": 880},
            {"title": "Dracula", "author": "Bram Stoker", "pages": 418},
            {"title": "Emma", "author": "Jane Austen", "pages": 474},
        ],
        "the list saved in books.json",
    )


def test_reads_whatever_the_file_holds(run, expect):
    books = 'title,author,pages\n"Hello, World",Sam Lee,12\n'
    result = run("ex09_books_to_json", files={"books.csv": books})
    result.should_print("Books: 1, pages: 12")
    expect(
        saved_books(result),
        [{"title": "Hello, World", "author": "Sam Lee", "pages": 12}],
        "the list saved in books.json",
    )
