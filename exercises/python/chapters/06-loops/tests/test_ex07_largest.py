def test_finds_the_largest(run):
    run("ex07_largest", typed="4\n12\n42\n7\n30\n").should_print(
        "How many numbers? 4",
        "Number: 12",
        "Number: 42",
        "Number: 7",
        "Number: 30",
        "The largest is 42.",
    )


def test_works_for_negative_numbers(run):
    run("ex07_largest", typed="3\n-7\n-3\n-10\n").should_print(
        "How many numbers? 3",
        "Number: -7",
        "Number: -3",
        "Number: -10",
        "The largest is -3.",
    )


def test_works_when_the_first_is_largest(run):
    run("ex07_largest", typed="2\n9\n5\n").should_print(
        "How many numbers? 2", "Number: 9", "Number: 5", "The largest is 9."
    )
