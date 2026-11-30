"""Exercise 7: Document the reading goal (solution)"""


def books_left(goal, finished):
    """Return how many more books you need to finish to reach goal, or 0 if you've reached it."""
    if finished >= goal:
        return 0
    return goal - finished


def goal_message(goal, finished):
    """Return a sentence for the report about progress towards a goal of finishing goal books.

    finished is the number of books finished so far.
    """
    left = books_left(goal, finished)
    if left == 0:
        return f"Goal reached: {finished} books finished, with a goal of {goal}."
    return f"{left} more books to reach your goal of {goal}."


if __name__ == "__main__":
    print(goal_message(12, 9))
    print(goal_message(12, 14))
