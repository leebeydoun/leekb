import pytest


@pytest.mark.parametrize(
    "mark, message",
    [
        ("100", "Grade: A"),
        ("70", "Grade: A"),
        ("69", "Grade: B"),
        ("60", "Grade: B"),
        ("59", "Grade: C"),
        ("50", "Grade: C"),
        ("49", "Grade: D"),
        ("40", "Grade: D"),
        ("39", "Grade: U"),
        ("0", "Grade: U"),
        ("101", "A mark can't be more than 100."),
        ("seventy", "Type the mark as a whole number."),
        ("65.5", "Type the mark as a whole number."),
        ("", "Type the mark as a whole number."),
    ],
)
def test_grade(run, mark, message):
    run("ex08_exam_grade", typed=f"{mark}\n").should_print(f"Mark: {mark}", message)
