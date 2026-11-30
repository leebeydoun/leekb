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


def row(title, pages, rating):
    return {"title": title, "author": "Jane Austen", "pages": pages, "rating": rating}


def test_book_from_row(load, expect):
    ex = load("ex04_importer")
    expect(
        ex.book_from_row(row("Emma", "474", "")),
        {"title": "Emma", "author": "Jane Austen", "pages": 474, "finished": False, "rating": 0},
        "book_from_row on Emma with an empty rating",
    )
    expect(
        ex.book_from_row(row("Persuasion", "249", "4")),
        {"title": "Persuasion", "author": "Jane Austen", "pages": 249, "finished": True,
         "rating": 4},
        "book_from_row on Persuasion with rating 4",
    )
    refuses(ex.book_from_row, [row("Emma", "lots", "")], "book_from_row with pages 'lots'")
    refuses(ex.book_from_row, [row("Emma", "474", "7")], "book_from_row with rating 7")
    refuses(ex.book_from_row, [row("Emma", "474", "good")], "book_from_row with rating 'good'")
    refuses(ex.book_from_row, [row("", "474", "")], "book_from_row with an empty title")


def test_read_csv_keeps_good_rows_and_reports_bad_ones(load, expect):
    ex = load("ex04_importer")
    result = ex.read_csv("old-list.csv")
    if not isinstance(result, tuple) or len(result) != 2:
        raise AssertionError(f"read_csv should return two lists, but it returned {result!r}")
    books, problems = result
    expect([book["title"] for book in books], ["Persuasion", "Emma", "The Hobbit"],
           "the titles read from old-list.csv")
    if len(problems) != 2:
        raise AssertionError(
            f"old-list.csv has 2 bad rows, so read_csv should give 2 problems, but it gave {problems}"
        )
    for problem, line in zip(problems, [5, 6]):
        if not problem.startswith(f"line {line}: "):
            raise AssertionError(f"the problem {problem!r} should start with 'line {line}: '")
