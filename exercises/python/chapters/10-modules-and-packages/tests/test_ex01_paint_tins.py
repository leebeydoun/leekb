def test_part_of_a_tin_rounds_up(run):
    run("ex01_paint_tins", typed="4.5\n2.4\n").should_print(
        "Wall width in metres: 4.5",
        "Wall height in metres: 2.4",
        "Area: 10.8 square metres",
        "Tins needed: 3",
    )


def test_whole_number_of_tins(run):
    run("ex01_paint_tins", typed="5\n2\n").should_print(
        "Wall width in metres: 5",
        "Wall height in metres: 2",
        "Area: 10.0 square metres",
        "Tins needed: 2",
    )


def test_small_wall_needs_one_tin(run):
    run("ex01_paint_tins", typed="2\n1\n").should_print(
        "Wall width in metres: 2",
        "Wall height in metres: 1",
        "Area: 2.0 square metres",
        "Tins needed: 1",
    )
