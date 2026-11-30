def test_prints_the_counts(run):
    run("ex08_fix_the_survey").should_print("red: 3", "blue: 2", "green: 2")
