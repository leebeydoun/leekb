def test_prints_the_badge(run):
    run("ex04_name_badge").should_print(
        "****************",
        "* HELLO        *",
        "* my name is   *",
        "* Ada          *",
        "****************",
    )
