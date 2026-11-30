import subprocess
import sys
from pathlib import Path

# The working report module. Each bug below is planted in a copy of it.
WORKING = (Path(__file__).parent.parent / "solutions" / "ex05_report.py").read_text(encoding="utf-8")

BUGS = [
    (
        "pages_read adds up the pages of unfinished books too",
        'sum([book["pages"] for book in finished_books(books)])',
        'sum([book["pages"] for book in books])',
    ),
    (
        "average_rating counts the 0 rating of unfinished books",
        'ratings = [book["rating"] for book in finished_books(books)]',
        'ratings = [book["rating"] for book in books]',
    ),
    (
        "average_rating divides by zero when no book is finished",
        "    if len(ratings) == 0:\n        return 0.0\n",
        "",
    ),
    (
        "pages_by_author keeps only the last book by each author",
        'totals[author] = totals.get(author, 0) + book["pages"]',
        'totals[author] = book["pages"]',
    ),
    (
        "top_books puts the worst book first",
        '(-book["rating"], book["title"])',
        '(book["rating"], book["title"])',
    ),
    (
        "top_books ignores count and gives every finished book",
        "pairs[:count]",
        "pairs",
    ),
    (
        "top_books puts books with the same rating in reverse alphabetical order",
        '(-book["rating"], book["title"]) for book in finished_books(books)])',
        '(book["rating"], book["title"]) for book in finished_books(books)], reverse=True)',
    ),
]


def run_tests(workdir, report_code):
    """Put report_code in ex05_report.py, run the reader's tests with pytest and return the result."""
    (workdir / "ex05_report.py").write_text(report_code, encoding="utf-8")
    return subprocess.run(
        # -B stops Python caching the compiled module: each planted bug must be read afresh
        [sys.executable, "-B", "-m", "pytest", "ex08_test_report.py", "-q", "-p", "no:cacheprovider"],
        cwd=workdir,
        capture_output=True,
        text=True,
        timeout=60,
    )


def test_the_tests_pass_on_the_working_report(workdir):
    result = run_tests(workdir, WORKING)
    if result.returncode == 5:
        raise AssertionError("ex08_test_report.py has no tests: name each one test_something")
    if result.returncode != 0:
        lines = result.stdout.strip().splitlines()
        raise AssertionError(
            "your tests should all pass on a working ex05_report.py, but pytest reported:\n"
            + "\n".join(lines[-5:])
        )


def test_the_tests_catch_each_planted_bug(workdir):
    missed = []
    for description, old, new in BUGS:
        assert old in WORKING, f"the planted bug can't be made: {old!r} isn't in the solution"
        if run_tests(workdir, WORKING.replace(old, new, 1)).returncode == 0:
            missed.append(description)
    if missed:
        raise AssertionError(
            "your tests all passed with each of these bugs planted in ex05_report.py:\n"
            + "\n".join(f"- {bug}" for bug in missed)
        )
