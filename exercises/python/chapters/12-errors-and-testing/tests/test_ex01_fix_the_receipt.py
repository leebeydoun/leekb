def test_prints_the_receipt(run):
    run("ex01_fix_the_receipt").should_print("Items: 2", "First item: tea", "Cake costs 2.25")
