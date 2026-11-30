def test_counts_down_in_order(run):
    run("ex02_countdown").should_print("3", "2", "1", "Lift off!")
