def test_prints_both_lists(run):
    run("ex01_temperatures").should_print(
        "[57.2, 62.6, 68.0, 71.6, 59.0, 73.4, 66.2]",
        "[20, 22, 23]",
    )
