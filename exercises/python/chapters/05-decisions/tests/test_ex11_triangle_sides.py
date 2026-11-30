import pytest


@pytest.mark.parametrize(
    "sides, message",
    [
        (("3", "4", "5"), "A scalene triangle."),
        (("2", "2", "2"), "An equilateral triangle."),
        (("5", "5", "3"), "An isosceles triangle."),
        (("3", "5", "5"), "An isosceles triangle."),
        (("5", "3", "5"), "An isosceles triangle."),
        (("1", "2", "5"), "These sides don't make a triangle."),
        (("1", "2", "3"), "These sides don't make a triangle."),
        (("9", "4", "4"), "These sides don't make a triangle."),
        (("0", "4", "4"), "Each side must be a whole number above 0."),
        (("3", "four", "5"), "Each side must be a whole number above 0."),
        (("3", "4", "-5"), "Each side must be a whole number above 0."),
    ],
)
def test_triangle(run, sides, message):
    a, b, c = sides
    run("ex11_triangle_sides", typed=f"{a}\n{b}\n{c}\n").should_print(
        f"Side a: {a}", f"Side b: {b}", f"Side c: {c}", message
    )
