def test_prints_the_report(run):
    run("ex08_stock_check").should_print(
        "apples: in stock", "pears: sold out", "plums: in stock"
    )


def test_in_stock_still_works(load, expect):
    ex = load("ex08_stock_check")
    expect(ex.in_stock("pears"), False, 'in_stock("pears")')
    expect(ex.in_stock("plums"), True, 'in_stock("plums")')
