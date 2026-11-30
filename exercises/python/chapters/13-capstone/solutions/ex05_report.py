"""Exercise 5: The report (solution)"""


def finished_books(books):
    """Return a list of the finished books."""
    return [book for book in books if book["finished"]]


def pages_read(books):
    """Return the total number of pages in the finished books."""
    return sum([book["pages"] for book in finished_books(books)])


def average_rating(books):
    """Return the average rating of the finished books, to 1 decimal place.

    With no finished books, return 0.0.
    """
    ratings = [book["rating"] for book in finished_books(books)]
    if len(ratings) == 0:
        return 0.0
    return round(sum(ratings) / len(ratings), 1)


def pages_by_author(books):
    """Return a dictionary from each author to the pages of their finished books."""
    totals = {}
    for book in finished_books(books):
        author = book["author"]
        totals[author] = totals.get(author, 0) + book["pages"]
    return totals


def top_books(books, count):
    """Return the titles of the highest-rated finished books, best first, at most count of them.

    Books with the same rating are in alphabetical order.
    """
    # sorting puts the smallest first, so sort on minus the rating to put the best first
    pairs = sorted([(-book["rating"], book["title"]) for book in finished_books(books)])
    return [title for rating, title in pairs[:count]]


def report_lines(books):
    """Return the lines of the report as a list of strings."""
    lines = [
        f"Books in the log: {len(books)}",
        f"Finished: {len(finished_books(books))}",
        f"Pages read: {pages_read(books)}",
    ]
    if len(finished_books(books)) == 0:
        lines.append("Average rating: no finished books yet")
    else:
        lines.append(f"Average rating: {average_rating(books)} out of 5")
    totals = pages_by_author(books)
    lines.append("Pages by author:")
    for author in sorted(totals):
        lines.append(f"  {author}: {totals[author]}")
    lines.append("Top books:")
    for title in top_books(books, 3):
        lines.append(f"  {title}")
    return lines


if __name__ == "__main__":
    sample = [
        {"title": "Emma", "author": "Jane Austen", "pages": 474, "finished": True, "rating": 3},
        {"title": "Dracula", "author": "Bram Stoker", "pages": 418, "finished": False, "rating": 0},
    ]
    for line in report_lines(sample):
        print(line)
