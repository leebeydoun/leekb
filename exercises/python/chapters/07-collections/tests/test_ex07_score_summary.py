def test_four_scores(run):
    run("ex07_score_summary", typed="12 7 19 4\n").should_print(
        "Scores: 12 7 19 4", "Highest: 19", "Lowest: 4", "Average: 10.5"
    )


def test_average_is_rounded(run):
    run("ex07_score_summary", typed="10 10 11\n").should_print(
        "Scores: 10 10 11", "Highest: 11", "Lowest: 10", "Average: 10.3"
    )


def test_one_score(run):
    run("ex07_score_summary", typed="8\n").should_print(
        "Scores: 8", "Highest: 8", "Lowest: 8", "Average: 8.0"
    )
