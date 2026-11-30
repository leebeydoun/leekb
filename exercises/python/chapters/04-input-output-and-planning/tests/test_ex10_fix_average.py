def test_the_worked_example(run):
    run("ex10_fix_average", typed="60\n70\n80\n").should_print(
        "First mark: 60", "Second mark: 70", "Third mark: 80", "Average: 70.0"
    )


def test_an_average_with_a_decimal(run):
    run("ex10_fix_average", typed="55\n60\n62\n").should_print(
        "First mark: 55", "Second mark: 60", "Third mark: 62", "Average: 59.0"
    )


def test_another_average(run):
    run("ex10_fix_average", typed="50\n51\n51\n").should_print(
        "First mark: 50", "Second mark: 51", "Third mark: 51", "Average: 50.7"
    )
