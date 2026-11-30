# Python exercises

Exercises for the Python guide, one folder per chapter. Each chapter folder has three parts:

- `exercises/`: the files you edit. The task is written at the top of each file.
- `solutions/`: finished versions to compare with once you've tried.
- `tests/`: checks that run your program and compare what it prints with what it should print.

## Setting up

You need uv, which installs Python and runs these files. The guide's "Installing Python" page
explains how to install it. Then open a terminal in this folder and run:

    uv run check.py 01

On the first run, uv sets up the test tool and downloads Python if it needs a suitable version. The
checker then reports which exercises pass in `chapters/01-getting-started`.

## Working on an exercise

Run one of your files to see what it prints:

    uv run chapters/01-getting-started/exercises/ex01_greeting.py

Check every exercise in a chapter:

    uv run check.py 01

Check the solutions instead of your own files:

    uv run check.py 01 --solutions

## Projects

The `projects/` folder holds four larger programs, each built in stages, with the same three parts
as a chapter folder. Check one by its folder name:

    uv run check.py budget-calculator

## Exercises that use files

From chapter 11, some programs read and write files beside them. Run those from inside their
folder, so the program finds its files:

    cd chapters/11-files/exercises
    uv run ex01_list_notes.py

The checker always tests on a fresh copy of the folder, so your files aren't changed by a check.
