def test_skips_bad_lines_and_averages_the_rest(run):
    run("ex12_score_file").should_print(
        "Skipped line 3: invalid literal for int() with base 10: 'abc'",
        "Skipped line 5: 130 is not between 0 and 100",
        "Average of 4 scores: 71.5",
    )


def test_accepts_both_ends_of_the_range(run):
    run("ex12_score_file", files={"scores.txt": "0\n100\n-1\n"}).should_print(
        "Skipped line 3: -1 is not between 0 and 100",
        "Average of 2 scores: 50.0",
    )


def test_handles_a_file_with_no_valid_scores(run):
    run("ex12_score_file", files={"scores.txt": "ten\n200\n"}).should_print(
        "Skipped line 1: invalid literal for int() with base 10: 'ten'",
        "Skipped line 2: 200 is not between 0 and 100",
        "No valid scores.",
    )


def test_handles_a_missing_file(run, workdir):
    (workdir / "scores.txt").unlink()
    run("ex12_score_file").should_print("scores.txt not found.")


def test_parse_score_refuses_bad_values(load, expect):
    ex = load("ex12_score_file")
    expect(ex.parse_score("85"), 85, 'parse_score("85")')
    for text in ["abc", "101", "-5"]:
        try:
            result = ex.parse_score(text)
        except ValueError:
            continue
        raise AssertionError(
            f'parse_score("{text}") should raise ValueError, but it returned {result!r}'
        )
