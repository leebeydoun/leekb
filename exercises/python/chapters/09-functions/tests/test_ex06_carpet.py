def test_area(load, expect):
    ex = load("ex06_carpet")
    expect(ex.area(3, 4), 12, "area(3, 4)")
    expect(ex.area(5, 2), 10, "area(5, 2)")


def test_carpet_cost(load, expect):
    ex = load("ex06_carpet")
    expect(ex.carpet_cost(3, 4), 144, "carpet_cost(3, 4)")
    expect(ex.carpet_cost(2, 5, price=10), 100, "carpet_cost(2, 5, price=10)")


def test_program_output(run):
    run("ex06_carpet").should_print(
        "A 3 by 4 room is 12 square metres.",
        "Carpet costs £144.",
        "Carpet costs £240 at £20 a square metre.",
    )
