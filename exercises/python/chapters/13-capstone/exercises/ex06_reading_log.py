"""Exercise 6: The reading log

This is stage 5, the last: the menu that joins the other stages into one program. It's the only
file that asks questions and prints, and it imports from your files for exercises 2 to 5, so
finish those first.

The menu, list_books and report_command are done. Write the three other commands. Each one asks
its questions with input(), in this order and with these prompts, and catches ValueError:

add_command asks "Title: ", "Author: " and "Pages: ". It makes the book with make_book, using
whole_number for the pages, and adds it with add_book. Then it saves the log and prints
"Added <title>.", using the title from the new book. If anything raises ValueError, it prints
"Not added: <the error's message>." and saves nothing.

finish_command asks "Title: " and "Rating from 1 to 5: ". It finds the book with find_book and
finishes it with finish_book, using whole_number for the rating. Then it saves the log and prints
"Finished <title>.", using the title from the log. On a ValueError, it prints
"Not changed: <the error's message>." and saves nothing.

import_command asks "CSV file: " and reads that file with read_csv. If there's no such file, it
prints "There's no file called <name>." and stops. Otherwise it adds each book with add_book. A
book whose title is already in the log is skipped, with the message "skipped: <the error's
message>" added to the list of problems. Then it saves the log, prints "Added <number> books." and
prints each problem on its own line, after two spaces.

Run it from inside the exercises folder: uv run ex06_reading_log.py
"""

from ex02_books import add_book, describe_book, find_book, finish_book, make_book
from ex03_storage import load_books, save_books
from ex04_importer import read_csv, whole_number
from ex05_report import report_lines

LOG_FILE = "books.json"


def list_books(books):
    """Print one line for each book in the log."""
    if len(books) == 0:
        print("The log is empty.")
    for book in books:
        print(describe_book(book))


def add_command(books):
    """Ask for a new book's details, then add it to the log and save."""


def finish_command(books):
    """Ask which book was finished and its rating, then update the log and save."""


def import_command(books):
    """Ask for a CSV file, add its books to the log and save."""


def report_command(books):
    """Print the report."""
    for line in report_lines(books):
        print(line)


def main():
    """Load the log, then show the menu until the user chooses to quit."""
    try:
        books = load_books(LOG_FILE)
    except ValueError as error:
        print(f"Can't read {LOG_FILE}: {error}.")
        return
    while True:
        print()
        print(f"Reading log: {len(books)} books")
        print("1 list, 2 add, 3 finish, 4 import, 5 report, 6 quit")
        choice = input("Choose 1 to 6: ").strip()
        if choice == "1":
            list_books(books)
        elif choice == "2":
            add_command(books)
        elif choice == "3":
            finish_command(books)
        elif choice == "4":
            import_command(books)
        elif choice == "5":
            report_command(books)
        elif choice == "6":
            print("Goodbye.")
            break
        else:
            print("Please type a number from 1 to 6.")


if __name__ == "__main__":
    main()
