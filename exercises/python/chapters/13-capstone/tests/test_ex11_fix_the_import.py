def test_prints_the_checked_rows(run):
    run("ex11_fix_the_import").should_print(
        "Persuasion: 249 pages, rated 4",
        "Emma: 474 pages, not finished",
        "The Hobbit: 310 pages, rated 5",
        "line 5 skipped: pages must be a whole number",
        "line 6 skipped: the rating must be from 1 to 5",
        "3 books read, 2 rows skipped",
    )
