def test_two_coats(run):
    run("ex09_paint", typed="4.5\n2.4\n2\n").should_print(
        "Wall width (m): 4.5",
        "Wall height (m): 2.4",
        "Coats: 2",
        "Wall area: 10.80 square metres",
        "Paint needed: 1.80 litres",
    )


def test_one_coat(run):
    run("ex09_paint", typed="5\n3\n1\n").should_print(
        "Wall width (m): 5",
        "Wall height (m): 3",
        "Coats: 1",
        "Wall area: 15.00 square metres",
        "Paint needed: 1.25 litres",
    )
