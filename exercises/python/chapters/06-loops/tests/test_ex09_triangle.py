def test_prints_a_triangle_of_height_4(run):
    run("ex09_triangle", typed="4\n").should_print("Height: 4", "*", "**", "***", "****")


def test_prints_a_triangle_of_height_1(run):
    run("ex09_triangle", typed="1\n").should_print("Height: 1", "*")
