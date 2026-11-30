"""Check your answers to one chapter's exercises.

Run it from this folder with the chapter's number:

    uv run check.py 01

For a project, give its folder name instead, such as uv run check.py budget-calculator.

Add --solutions to check the finished solutions instead of your own files.
"""

import sys
from pathlib import Path

import pytest

HERE = Path(__file__).parent


class Report:
    """Collects one result per exercise and prints them in plain English."""

    def __init__(self) -> None:
        self.results: dict[str, str | None] = {}

    def pytest_runtest_logreport(self, report) -> None:
        # tests/test_ex01_greeting.py -> ex01_greeting
        exercise = Path(report.fspath).stem.removeprefix("test_")
        if report.failed:
            message = report.longrepr.reprcrash.message
            self.results[exercise] = message.removeprefix("AssertionError: ")
        elif report.when == "call":
            self.results.setdefault(exercise, None)

    def show(self) -> None:
        for exercise, problem in sorted(self.results.items()):
            if problem is None:
                print(f"  passed  {exercise}")
            else:
                print(f"  not yet {exercise}")
                for line in problem.splitlines():
                    print(f"          {line}")
        passed = sum(problem is None for problem in self.results.values())
        print(f"\n{passed} of {len(self.results)} exercises pass.")


def main() -> int:
    args = [arg for arg in sys.argv[1:] if arg != "--solutions"]
    extra = ["--solutions"] if "--solutions" in sys.argv else []
    if len(args) != 1:
        print("Say which chapter to check, for example: uv run check.py 01")
        return 2

    if args[0].isdigit():
        number = args[0].zfill(2)
        matches = sorted((HERE / "chapters").glob(f"{number}-*"))
        missing = f"There is no chapter {number} in the chapters folder."
    else:
        matches = sorted((HERE / "projects").glob(f"*{args[0]}*"))
        missing = f"There is no project called {args[0]} in the projects folder."
    if not matches:
        print(missing)
        return 2

    chapter = matches[0]
    print(f"Checking {chapter.name}\n")
    report = Report()
    # the report replaces pytest's own output, which is written for programmers who know pytest
    code = pytest.main(
        [str(chapter / "tests"), "-p", "no:terminal", *extra], plugins=[report]
    )
    report.show()
    return int(code)


if __name__ == "__main__":
    sys.exit(main())
