"""Exercise 1: Sample books (solution)"""

# Each book is a dictionary with the five keys from the plan, in the same order every time.
books = [
    {
        "title": "Persuasion",
        "author": "Jane Austen",
        "pages": 249,
        "finished": True,
        "rating": 4,
    },
    {
        "title": "Emma",
        "author": "Jane Austen",
        "pages": 474,
        "finished": True,
        "rating": 3,
    },
    {
        "title": "Dracula",
        "author": "Bram Stoker",
        "pages": 418,
        "finished": False,
        "rating": 0,
    },
]

print(f"{len(books)} sample books")
