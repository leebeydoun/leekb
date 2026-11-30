import json


def saved_books(result):
    return json.loads((result.folder / "books.json").read_text(encoding="utf-8"))


def titles(books):
    return [book["title"] for book in books]


def check_saved(result, expected_titles, when):
    got = titles(saved_books(result))
    if got != expected_titles:
        raise AssertionError(
            f"after {when}, books.json should hold {expected_titles}, but it holds {got}"
        )


SAMPLE = ["Small Island", "The Hobbit", "Middlemarch"]


def test_adding_a_book(run):
    result = run("ex06_reading_log", typed="2\n The Sea \nIris Murdoch\n528\n6\n")
    result.should_contain("Added The Sea.")
    check_saved(result, SAMPLE + ["The Sea"], "adding The Sea")
    if saved_books(result)[3]["finished"] is not False:
        raise AssertionError("a book that has just been added should be saved as not finished")


def test_adding_a_bad_book_is_refused(run):
    result = run("ex06_reading_log", typed="2\nThe Sea\nIris Murdoch\nten\n2\nthe hobbit\nX\n9\n6\n")
    result.should_contain(
        "Not added: pages must be a whole number, not 'ten'.",
        "Not added: there's already a book called the hobbit.",
    )
    check_saved(result, SAMPLE, "two refused books")


def test_finishing_a_book(run):
    result = run("ex06_reading_log", typed="3\nmiddlemarch\n4\n6\n")
    result.should_contain("Rating from 1 to 5: 4", "Finished Middlemarch.")
    book = saved_books(result)[2]
    if book["finished"] is not True or book["rating"] != 4:
        raise AssertionError(f"after finishing Middlemarch with 4, books.json holds {book}")


def test_finishing_is_refused_for_bad_answers(run):
    result = run("ex06_reading_log", typed="3\nDracula\n4\n3\nMiddlemarch\n9\n6\n")
    result.should_contain(
        "Not changed: there's no book called Dracula.",
        "Not changed: the rating must be from 1 to 5.",
    )
    if saved_books(result)[2]["finished"] is not False:
        raise AssertionError("a refused rating shouldn't change Middlemarch in books.json")


def test_importing_a_csv_file(run):
    result = run("ex06_reading_log", typed="4\nold-list.csv\n6\n")
    result.should_contain(
        "Added 2 books.",
        "  line 5: pages must be a whole number, not 'lots'",
        "  line 6: the rating must be from 1 to 5",
        "  skipped: there's already a book called The Hobbit",
    )
    check_saved(result, SAMPLE + ["Persuasion", "Emma"], "importing old-list.csv")


def test_importing_a_missing_file(run):
    result = run("ex06_reading_log", typed="4\nnope.csv\n6\n")
    result.should_contain("There's no file called nope.csv.")
