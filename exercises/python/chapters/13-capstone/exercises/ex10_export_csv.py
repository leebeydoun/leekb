"""Exercise 10: Exporting to CSV

Requirement: the user can save the whole log as a CSV file, to open in a spreadsheet. The file
has the same columns as the files the importer reads, so the importer can read it back.

Write export_csv(books, path). It writes a header row of title, author, pages and rating, then one
row for each book. An unfinished book's rating is left empty. For Emma, finished with a rating of
3, and Dracula, not finished, the file holds:

    title,author,pages,rating
    Emma,Jane Austen,474,3
    Dracula,Bram Stoker,418,

Use csv.writer, and open the file with newline="" as you do for reading CSV files.

Run this file from inside the exercises folder. It writes export.csv there.
"""

import csv


def export_csv(books, path):
    """Write the books to a CSV file in the format the importer reads.

    The columns are title, author, pages and rating. An unfinished book has an empty rating.
    """


if __name__ == "__main__":
    books = [
        {"title": "Emma", "author": "Jane Austen", "pages": 474, "finished": True, "rating": 3},
        {"title": "Dracula", "author": "Bram Stoker", "pages": 418, "finished": False, "rating": 0},
    ]
    export_csv(books, "export.csv")
    print("Wrote export.csv")
