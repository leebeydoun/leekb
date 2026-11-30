def test_draws_a_5_by_3_box(run):
    run("ex10_box", typed="5\n3\n").should_print("Width: 5", "Height: 3", "#####", "#...#", "#####")


def test_draws_a_4_by_4_box(run):
    run("ex10_box", typed="4\n4\n").should_print(
        "Width: 4", "Height: 4", "####", "#..#", "#..#", "####"
    )
