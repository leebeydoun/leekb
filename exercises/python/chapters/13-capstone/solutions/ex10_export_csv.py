"""Exercise 10: Exporting to CSV (solution)"""

import csv


def export_csv(books, path):
    """Write the books to a CSV file in the format the importer reads.

    The columns are title, author, pages and rating. An unfinished book has an empty rating.
    """
    with open(path, "w", encoding="utf-8", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["title", "author", "pages", "rating"])
        for book in books:
            if book["finished"]:
                rating = book["rating"]
            else:
                rating = ""
            writer.writerow([book["title"], book["author"], book["pages"], rating])


if __name__ == "__main__":
    books = [
        {"title": "Emma", "author": "Jane Austen", "pages": 474, "finished": True, "rating": 3},
        {"title": "Dracula", "author": "Bram Stoker", "pages": 418, "finished": False, "rating": 0},
    ]
    export_csv(books, "export.csv")
    print("Wrote export.csv")
