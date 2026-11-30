def test_prints_the_receipt(run):
    run("ex09_receipt").should_print("Bread: 120p", "Milk: 95p", "Eggs: 210p", "Total: 425p")
