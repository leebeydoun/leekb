"""Exercise 1: Sample books

Write three sample books for the reading log, in the format from the plan. Each book is a
dictionary with these five keys:

    "title"     the title, a string that isn't empty
    "author"    the author, a string that isn't empty
    "pages"     the number of pages, a whole number of at least 1
    "finished"  True if the book is finished, False if not
    "rating"    a whole number from 1 to 5 for a finished book, and 0 for an unfinished one

Among the three books there must be:

- at least one finished book and at least one unfinished book
- two finished books by the same author, so the report has pages to add up for one author

Put the books in the list called books. The test checks each book against the plan.
"""

books = []

print(f"{len(books)} sample books")
