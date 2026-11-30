def test_stops_once_the_savings_reach_100(run):
    run("ex02_savings").should_print("After 7 weeks Sam has 105 pounds.")
