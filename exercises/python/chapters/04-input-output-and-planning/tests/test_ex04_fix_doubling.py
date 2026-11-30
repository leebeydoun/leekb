def test_doubles_21(run):
    run("ex04_fix_doubling", typed="21\n").should_print(
        "Pick a whole number: 21", "Twice that is 42"
    )


def test_doubles_5(run):
    run("ex04_fix_doubling", typed="5\n").should_print(
        "Pick a whole number: 5", "Twice that is 10"
    )
