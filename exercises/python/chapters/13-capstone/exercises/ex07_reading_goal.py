"""Exercise 7: Document the reading goal

These two functions are for a new line in the report: progress towards a goal of finishing a
number of books this year. They work, but they have no docstrings.

Add a docstring to each function. Its first line says what the function returns, in terms of its
parameters, such as "Return how many more books ...". Add more lines after a blank line if
something isn't clear from the first line. Don't change what the functions do.

Run this file to see two messages. To read your docstrings the way another programmer would, add
help(goal_message) at the end and run the file again.
"""


def books_left(goal, finished):
    if finished >= goal:
        return 0
    return goal - finished


def goal_message(goal, finished):
    left = books_left(goal, finished)
    if left == 0:
        return f"Goal reached: {finished} books finished, with a goal of {goal}."
    return f"{left} more books to reach your goal of {goal}."


if __name__ == "__main__":
    print(goal_message(12, 9))
    print(goal_message(12, 14))
