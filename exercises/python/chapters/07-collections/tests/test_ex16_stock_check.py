def test_processes_the_orders(run):
    run("ex16_stock_check").should_print(
        "Sent 3 apples",
        "Not enough pears: have 1, wanted 2",
        "Sent 4 plums",
        "Sent 1 pears",
        "Sent 2 apples",
        "Out of stock: apples, pears",
    )
