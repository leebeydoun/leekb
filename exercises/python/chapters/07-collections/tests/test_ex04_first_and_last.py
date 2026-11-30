def test_python(run):
    run("ex04_first_and_last", typed="python\n").should_print(
        "Word: python", "First letter: p", "Last letter: n", "Middle: ytho"
    )


def test_another_length(run):
    run("ex04_first_and_last", typed="cat\n").should_print(
        "Word: cat", "First letter: c", "Last letter: t", "Middle: a"
    )
