def test_prints_minutes_and_seconds(run):
    run("ex03_minutes_and_seconds").should_print("12", "34")
