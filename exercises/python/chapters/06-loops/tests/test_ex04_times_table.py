def test_prints_the_seven_times_table(run):
    run("ex04_times_table", typed="7\n").should_print(
        "Which times table? 7",
        "7 x 1 = 7",
        "7 x 2 = 14",
        "7 x 3 = 21",
        "7 x 4 = 28",
        "7 x 5 = 35",
        "7 x 6 = 42",
        "7 x 7 = 49",
        "7 x 8 = 56",
        "7 x 9 = 63",
        "7 x 10 = 70",
        "7 x 11 = 77",
        "7 x 12 = 84",
    )


def test_works_for_another_table(run):
    result = run("ex04_times_table", typed="3\n")
    result.should_contain("3 x 1 = 3", "3 x 12 = 36")
    if "3 x 13" in result.output:
        raise AssertionError("your program should stop at 3 x 12, but it printed 3 x 13")
