def test_prints_the_shares(run):
    run("ex01_pizza_party").should_print("Slices: 24", "Each friend gets: 4", "Left over: 4")
