def test_price_with_pence(run):
    run("ex08_fix_coffee", typed="2.80\n5\n").should_print(
        "Price of one coffee (£): 2.80", "Cups per week: 5", "That's £14.00 a week."
    )


def test_whole_pound_price(run):
    run("ex08_fix_coffee", typed="3\n7\n").should_print(
        "Price of one coffee (£): 3", "Cups per week: 7", "That's £21.00 a week."
    )
