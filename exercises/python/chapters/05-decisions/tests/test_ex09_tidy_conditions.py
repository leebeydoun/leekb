import pytest


@pytest.mark.parametrize(
    "temperature, message",
    [
        ("17", "Not comfortable."),
        ("18", "Comfortable."),
        ("21", "Comfortable."),
        ("24", "Comfortable."),
        ("25", "Not comfortable."),
    ],
)
def test_output_is_unchanged(run, temperature, message):
    run("ex09_tidy_conditions", typed=f"{temperature}\n").should_print(
        f"Temperature: {temperature}", message
    )


def test_conditions_are_tidy(workdir):
    code = (workdir / "ex09_tidy_conditions.py").read_text(encoding="utf-8")
    program = code.split('"""')[-1]
    if "True" in program or "False" in program:
        raise AssertionError(
            "your program still writes True or False: set comfortable straight from the "
            "comparison, and write if comfortable: instead of comparing it with True"
        )
    if program.count("if ") > 1:
        raise AssertionError(
            "your program has more than one if: one if with an else is enough"
        )
    lines = [line for line in program.splitlines() if line.startswith("comfortable =")]
    if len(lines) != 1 or lines[0].count("<") < 2:
        raise AssertionError(
            "set comfortable in one line with a chained comparison, such as "
            "comfortable = 18 <= temperature <= 24"
        )
