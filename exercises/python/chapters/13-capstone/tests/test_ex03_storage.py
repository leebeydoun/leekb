import json

SAMPLE_TITLES = ["Small Island", "The Hobbit", "Middlemarch"]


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


def test_loads_the_sample_log(load, expect):
    ex = load("ex03_storage")
    books = ex.load_books("books.json")
    if not isinstance(books, list):
        raise AssertionError(f"load_books('books.json') should give a list, but it gave {books!r}")
    expect([book["title"] for book in books], SAMPLE_TITLES, "the titles loaded from books.json")


def test_a_missing_file_gives_an_empty_log(load, expect):
    ex = load("ex03_storage")
    expect(ex.load_books("missing.json"), [], "load_books('missing.json')")


def test_saving_then_loading_gives_the_same_books(load, expect, workdir):
    ex = load("ex03_storage")
    books = [{"title": "Emma", "author": "Jane Austen", "pages": 474, "finished": True, "rating": 3}]
    ex.save_books(books, "saved.json")
    if not (workdir / "saved.json").exists():
        raise AssertionError("save_books(books, 'saved.json') should create saved.json, but it didn't")
    expect(json.loads((workdir / "saved.json").read_text(encoding="utf-8")), books,
           "the JSON in saved.json")
    expect(ex.load_books("saved.json"), books, "loading saved.json again")


def test_a_bad_log_raises_value_error(load, workdir):
    ex = load("ex03_storage")
    bad = [{"title": "Emma", "author": "Jane Austen", "pages": 0, "finished": False, "rating": 0}]
    (workdir / "bad.json").write_text(json.dumps(bad), encoding="utf-8")
    refuses(ex.load_books, ["bad.json"], "load_books on a book with 0 pages")
    (workdir / "broken.json").write_text('[{"title": ', encoding="utf-8")
    refuses(ex.load_books, ["broken.json"], "load_books on a file that isn't valid JSON")
