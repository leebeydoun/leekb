def test_each_function_has_a_docstring(load):
    ex = load("ex07_reading_goal")
    for name in ["books_left", "goal_message"]:
        doc = getattr(ex, name).__doc__
        if doc is None or doc.strip() == "":
            raise AssertionError(
                f"{name} has no docstring: put a string on the line after its def line"
            )
        if len(doc.strip()) < 20:
            raise AssertionError(
                f"the docstring of {name} is very short: say what the function returns"
            )


def test_the_functions_still_work(load, expect):
    ex = load("ex07_reading_goal")
    expect(ex.books_left(12, 9), 3, "books_left(12, 9)")
    expect(ex.books_left(12, 14), 0, "books_left(12, 14)")
    expect(ex.goal_message(12, 9), "3 more books to reach your goal of 12.", "goal_message(12, 9)")
