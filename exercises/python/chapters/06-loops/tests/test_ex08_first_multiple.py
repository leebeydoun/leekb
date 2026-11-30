def test_finds_the_first_multiple_of_7(run):
    run("ex08_first_multiple", typed="7\n").should_print("Divide by: 7", "The first is 105.")


def test_finds_100_itself(run):
    run("ex08_first_multiple", typed="50\n").should_print("Divide by: 50", "The first is 100.")


def test_reports_when_there_is_none(run):
    run("ex08_first_multiple", typed="250\n").should_print(
        "Divide by: 250", "There isn't one from 100 to 199."
    )
