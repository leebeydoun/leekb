def test_summarises_the_numbers(run):
    run("ex14_number_stats", typed="20\nten\n30\n10\n\n").should_print(
        "Number (blank to finish): 20",
        "Number (blank to finish): ten",
        "Whole numbers only.",
        "Number (blank to finish): 30",
        "Number (blank to finish): 10",
        "Number (blank to finish): ",
        "You typed 3 numbers.",
        "Total: 60",
        "Largest: 30",
    )


def test_handles_no_numbers(run):
    run("ex14_number_stats", typed="\n").should_print(
        "Number (blank to finish): ", "You didn't type any numbers."
    )
