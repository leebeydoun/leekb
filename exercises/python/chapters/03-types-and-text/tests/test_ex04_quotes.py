def test_prints_three_lines(run):
    run("ex04_quotes").should_print(
        "Don't panic.",
        'The sign said "Exit".',
        'It\'s called "Python".',
    )
