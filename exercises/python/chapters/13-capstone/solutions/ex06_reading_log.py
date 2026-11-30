"""Exercise 6: The reading log (solution)"""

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
    title = input("Title: ")
    author = input("Author: ")
    pages = input("Pages: ")
    try:
        book = make_book(title, author, whole_number(pages, "pages"))
        add_book(books, book)
    except ValueError as error:
        print(f"Not added: {error}.")
        return
    save_books(books, LOG_FILE)
    print(f"Added {book['title']}.")


def finish_command(books):
    """Ask which book was finished and its rating, then update the log and save."""
    title = input("Title: ")
    rating = input("Rating from 1 to 5: ")
    try:
        book = find_book(books, title)
        finish_book(book, whole_number(rating, "the rating"))
    except ValueError as error:
        print(f"Not changed: {error}.")
        return
    save_books(books, LOG_FILE)
    print(f"Finished {book['title']}.")


def import_command(books):
    """Ask for a CSV file, add its books to the log and save."""
    path = input("CSV file: ")
    try:
        new_books, problems = read_csv(path)
    except FileNotFoundError:
        print(f"There's no file called {path}.")
        return
    added = 0
    for book in new_books:
        try:
            add_book(books, book)
            added += 1
        except ValueError as error:
            problems.append(f"skipped: {error}")
    save_books(books, LOG_FILE)
    print(f"Added {added} books.")
    for problem in problems:
        print(f"  {problem}")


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
