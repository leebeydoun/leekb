def test_prints_the_total(run):
    run("ex04_fix_scores").should_print("Total: 49")


def test_saves_one_score_per_line(run):
    result = run("ex04_fix_scores")
    if result.error:
        raise AssertionError(f"your program stopped with an error: {result.error}")
    saved = (result.folder / "scores.txt").read_text(encoding="utf-8")
    if saved != "12\n7\n30\n":
        raise AssertionError(f"scores.txt should hold 12, 7 and 30 on separate lines, but it holds {saved!r}")
