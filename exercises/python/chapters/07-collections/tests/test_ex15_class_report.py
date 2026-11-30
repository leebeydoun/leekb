def test_three_results(run):
    run("ex15_class_report", typed="Kofi 14\nAda 17\nMei 9\n\n").should_print(
        "Result: Kofi 14",
        "Result: Ada 17",
        "Result: Mei 9",
        "Result: ",
        "Ada: 17",
        "Kofi: 14",
        "Mei: 9",
        "Average: 13.3",
        "Best: Ada (17)",
    )


def test_best_comes_last(run):
    run("ex15_class_report", typed="Zoe 8\nBen 12\n\n").should_print(
        "Result: Zoe 8",
        "Result: Ben 12",
        "Result: ",
        "Ben: 12",
        "Zoe: 8",
        "Average: 10.0",
        "Best: Ben (12)",
    )
