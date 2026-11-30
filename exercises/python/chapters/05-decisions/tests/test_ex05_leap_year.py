import pytest


@pytest.mark.parametrize(
    "year, leap",
    [("2024", True), ("2023", False), ("1900", False), ("2000", True), ("2100", False)],
)
def test_leap_years(run, year, leap):
    answer = f"{year} is a leap year." if leap else f"{year} is not a leap year."
    run("ex05_leap_year", typed=f"{year}\n").should_print(f"Year: {year}", answer)
