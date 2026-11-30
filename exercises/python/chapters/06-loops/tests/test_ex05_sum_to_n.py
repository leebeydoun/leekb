def test_adds_up_to_10(run):
    run("ex05_sum_to_n", typed="10\n").should_print(
        "Add up to: 10", "The total of 1 to 10 is 55."
    )


def test_adds_up_to_100(run):
    run("ex05_sum_to_n", typed="100\n").should_print(
        "Add up to: 100", "The total of 1 to 100 is 5050."
    )


def test_adds_up_to_1(run):
    run("ex05_sum_to_n", typed="1\n").should_print("Add up to: 1", "The total of 1 to 1 is 1.")
