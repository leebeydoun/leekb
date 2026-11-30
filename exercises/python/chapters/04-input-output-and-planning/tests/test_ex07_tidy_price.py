def test_pound_sign_and_comma(run):
    run("ex07_tidy_price", typed="£1,299.99\n").should_print(
        "Price: £1,299.99", "Two of those cost £2,599.98"
    )


def test_spaces_around_the_price(run):
    run("ex07_tidy_price", typed="  45  \n").should_print(
        "Price:   45  ", "Two of those cost £90.00"
    )


def test_spaces_and_a_pound_sign(run):
    run("ex07_tidy_price", typed=" £8.25\n").should_print(
        "Price:  £8.25", "Two of those cost £16.50"
    )
