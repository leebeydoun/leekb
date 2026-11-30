import pytest


def test_whole_number(run):
    run("ex07_check_the_age", typed="12\n").should_print("Age: 12", "Next year you'll be 13.")


@pytest.mark.parametrize("answer", ["twelve", "12.5", "", "-3"])
def test_not_a_whole_number(run, answer):
    run("ex07_check_the_age", typed=f"{answer}\n").should_print(
        f"Age: {answer}", "Please type your age in digits, such as 12."
    )
