def test_the_worked_example(run):
    run("stage1_income", typed="2150\n").should_print(
        "Monthly take-home pay (£): 2150", "Yearly: £25,800.00", "Weekly: £496.15"
    )


def test_pay_with_pence(run):
    run("stage1_income", typed="1800.50\n").should_print(
        "Monthly take-home pay (£): 1800.50", "Yearly: £21,606.00", "Weekly: £415.50"
    )
