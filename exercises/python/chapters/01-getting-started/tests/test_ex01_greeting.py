def test_prints_both_lines(run):
    run("ex01_greeting").should_print("Hello, world!", "I am learning Python.")
