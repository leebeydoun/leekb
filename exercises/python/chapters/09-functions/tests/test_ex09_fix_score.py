def test_add_points_returns_the_new_score(load, expect):
    ex = load("ex09_fix_score")
    expect(ex.add_points(5, 3), 8, "add_points(5, 3)")
    expect(ex.add_points(0, 10), 10, "add_points(0, 10)")


def test_no_global_statement(workdir):
    for line in (workdir / "ex09_fix_score.py").read_text(encoding="utf-8").splitlines():
        if line.strip().startswith("global "):
            raise AssertionError("solve this without the global statement: pass the score in and return it")


def test_program_prints_the_score(run):
    run("ex09_fix_score").should_print("Score: 8")
