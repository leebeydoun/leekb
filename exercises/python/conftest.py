"""Shared test helpers.

Every chapter and project folder has the same three parts:

- exercises/  the files you edit
- solutions/  finished versions to compare with
- tests/      checks that run a program and look at what it prints or returns

Tests use your files in exercises/ by default. Pass --solutions to use the files of the same name in
solutions/ instead; the site's build does this to make sure every solution passes its own tests.

Each test works on a fresh copy of the folder, so a program that writes files can't change your
copies or affect the next test.
"""

import contextlib
import importlib.util
import io
import os
import shutil
import subprocess
import sys
from dataclasses import dataclass
from pathlib import Path

import pytest

SUPPORT = Path(__file__).parent / ".support"


def pytest_addoption(parser):
    parser.addoption(
        "--solutions",
        action="store_true",
        help="test the files in solutions/ instead of exercises/",
    )


@dataclass
class Result:
    """What a program printed, the last line of any error message, and the folder it ran in."""

    output: str
    error: str
    lines: list[str]
    folder: Path

    def should_print(self, *expected: str) -> None:
        """Fail with a plain-English message unless the program printed exactly these lines."""
        if self.error:
            raise AssertionError(f"your program stopped with an error: {self.error}")
        if self.lines != list(expected):
            wanted = "\n".join(f"    {line}" for line in expected)
            got = "\n".join(f"    {line}" for line in self.lines) or "    (nothing)"
            raise AssertionError(
                f"your program should print\n{wanted}\nbut it printed\n{got}"
            )

    def should_contain(self, *expected: str) -> None:
        """Fail unless each of these pieces of text appears somewhere in the output."""
        if self.error:
            raise AssertionError(f"your program stopped with an error: {self.error}")
        for piece in expected:
            if piece not in self.output:
                got = "\n".join(f"    {line}" for line in self.lines) or "    (nothing)"
                raise AssertionError(
                    f"your program should print {piece!r} somewhere, but it printed\n{got}"
                )


@pytest.fixture
def workdir(request, tmp_path):
    """A fresh copy of this chapter's exercises/ (or solutions/) folder to run programs in."""
    folder = "solutions" if request.config.getoption("--solutions") else "exercises"
    source = Path(request.path).parent.parent / folder
    copy = tmp_path / folder
    shutil.copytree(source, copy, ignore=shutil.ignore_patterns("__pycache__"))
    return copy


@pytest.fixture
def run(workdir):
    """Run a program and return what it printed.

    run("ex01_greeting") runs ex01_greeting.py. run("ex02_age", typed="Ada\\n36\\n") sends those
    answers to input() as if someone typed them, and they show in the output as in a terminal.
    run("ex03_notes", files={"notes.txt": "milk\\n"}) creates files beside the program first.
    """

    def run_program(name: str, typed: str = "", files: dict[str, str] | None = None) -> Result:
        for file_name, text in (files or {}).items():
            (workdir / file_name).write_text(text, encoding="utf-8")
        env = {
            **os.environ,
            "PYTHON_COLORS": "0",
            "PYTHONIOENCODING": "utf-8",
            "PYTHON_EXERCISES_ECHO": "1",
            "PYTHONPATH": str(SUPPORT),
        }
        try:
            finished = subprocess.run(
                [sys.executable, f"{name}.py"],
                cwd=workdir,
                input=typed,
                capture_output=True,
                text=True,
                timeout=10,
                env=env,
            )
        except subprocess.TimeoutExpired:
            raise AssertionError(
                "your program was still running after 10 seconds: check for a loop that never stops"
            ) from None
        error_lines = finished.stderr.strip().splitlines()
        if error_lines and error_lines[-1].startswith("EOFError"):
            error_lines[-1] = "it asked for more input than the test typed"
        return Result(
            output=finished.stdout,
            error=error_lines[-1] if error_lines else "",
            lines=finished.stdout.splitlines(),
            folder=workdir,
        )

    return run_program


class Module:
    """A loaded exercise file. Asking for a name it doesn't define gives a plain-English failure."""

    def __init__(self, module, file_name: str) -> None:
        self._module = module
        self._file_name = file_name

    def __getattr__(self, name: str):
        if not hasattr(self._module, name):
            raise AssertionError(f"{self._file_name} should define {name}, but it doesn't")
        return getattr(self._module, name)


@pytest.fixture
def load(workdir, monkeypatch):
    """Load a file's functions without showing what it prints, so a test can call them.

    ex = load("ex01_area") then ex.area(3, 4) calls the area function from ex01_area.py.
    """
    monkeypatch.chdir(workdir)
    monkeypatch.syspath_prepend(str(workdir))
    # modules the loaded files import are forgotten after the test, so a helper module with the
    # same name in another folder is imported afresh
    before = set(sys.modules)

    def load_module(name: str) -> Module:
        path = workdir / f"{name}.py"
        spec = importlib.util.spec_from_file_location(name, path)
        module = importlib.util.module_from_spec(spec)
        monkeypatch.setitem(sys.modules, name, module)
        monkeypatch.setattr(sys, "stdin", io.StringIO(""))
        try:
            with contextlib.redirect_stdout(io.StringIO()):
                spec.loader.exec_module(module)
        except Exception as error:  # report the reader's error, not the test's machinery
            raise AssertionError(
                f"{path.name} stopped with an error when loaded: {type(error).__name__}: {error}"
            ) from None
        return Module(module, path.name)

    yield load_module
    for name in set(sys.modules) - before:
        del sys.modules[name]


@pytest.fixture
def expect():
    """Compare a result with what it should be, in plain English.

    expect(ex.area(3, 4), 12, "area(3, 4)") fails with "area(3, 4) should be 12, but it was 7".
    """

    def check(actual, expected, what: str) -> None:
        if actual != expected:
            raise AssertionError(f"{what} should be {expected!r}, but it was {actual!r}")

    return check
