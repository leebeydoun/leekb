def test_every_check_passes(run):
    run("ex09_empty_average").should_print("All checks passed.")


def test_average_handles_every_case(load, expect):
    ex = load("ex09_empty_average")
    expect(ex.average([]), 0, "average([])")
    expect(ex.average([4, 6, 8]), 6, "average([4, 6, 8])")
    expect(ex.average([1, 2]), 1.5, "average([1, 2])")
