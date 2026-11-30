def test_prints_the_summary(run):
    run("ex05_book_ratings").should_print(
        "Ratings: 10",
        "Mean: 3.9",
        "Median: 4.0",
        "Rated 5: 3",
        "Rated 4: 4",
        "Rated 3: 2",
        "Rated 2: 1",
        "Rated 1: 0",
    )
