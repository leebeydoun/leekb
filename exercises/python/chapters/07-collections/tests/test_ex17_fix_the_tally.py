def test_counts_the_votes(run):
    run("ex17_fix_the_tally", typed="red blue red green red blue\n").should_print(
        "Votes: red blue red green red blue", "blue: 2", "green: 1", "red: 3"
    )
