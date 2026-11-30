def test_includes_the_exact_price(run):
    run("ex03_cheap_products", typed="2.5\n").should_print(
        "Most you'll spend: 2.5", "pencil", "rubber", "ruler"
    )


def test_everything(run):
    run("ex03_cheap_products", typed="10\n").should_print(
        "Most you'll spend: 10", "pencil", "notebook", "rubber", "ruler", "pen set"
    )


def test_nothing_cheap_enough(run):
    run("ex03_cheap_products", typed="0.4\n").should_print(
        "Most you'll spend: 0.4", "Nothing costs that little."
    )
