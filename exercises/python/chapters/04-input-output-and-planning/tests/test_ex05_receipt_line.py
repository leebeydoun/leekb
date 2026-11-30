def test_three_pens(run):
    run("ex05_receipt_line", typed="Pen\n1.2\n3\n").should_print(
        "Item: Pen",
        "Price of one (£): 1.2",
        "How many? 3",
        "3 x Pen at £1.20 = £3.60",
    )


def test_two_notebooks(run):
    run("ex05_receipt_line", typed="Notebook\n4.5\n2\n").should_print(
        "Item: Notebook",
        "Price of one (£): 4.5",
        "How many? 2",
        "2 x Notebook at £4.50 = £9.00",
    )
