def test_prints_the_rounded_shares(run):
    run("ex03_split_the_bill").should_print("Each pays: 15.83", "To the nearest pound: 16")
