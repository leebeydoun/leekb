def test_prints_the_doubles_below_1000(run):
    run("ex01_doubling").should_print(
        "1", "2", "4", "8", "16", "32", "64", "128", "256", "512"
    )
