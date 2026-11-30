def test_area_with_a_decimal(run):
    run("ex03_rectangle", typed="4\n2.5\n").should_print(
        "Width in metres: 4", "Height in metres: 2.5", "Area: 10.0 square metres"
    )


def test_another_rectangle(run):
    run("ex03_rectangle", typed="3.5\n2\n").should_print(
        "Width in metres: 3.5", "Height in metres: 2", "Area: 7.0 square metres"
    )
