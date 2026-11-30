def test_prints_all_three_lines(run):
    run("ex08_fix_the_imports").should_print(
        "Longest side: 5.0", "Middle value: 4", "Most common letter: s"
    )
