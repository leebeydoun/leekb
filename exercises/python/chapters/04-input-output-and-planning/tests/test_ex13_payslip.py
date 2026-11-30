def test_tidies_the_name(run):
    run("ex13_payslip", typed="  ada lovelace  \n12.5\n37.5\n").should_print(
        "Name:   ada lovelace  ",
        "Hourly rate (£): 12.5",
        "Hours this week: 37.5",
        "Payslip for Ada Lovelace",
        "Hourly rate        12.50",
        "Hours              37.50",
        "Pay               468.75",
    )


def test_pay_over_a_thousand(run):
    run("ex13_payslip", typed="GRACE HOPPER\n25.5\n40\n").should_print(
        "Name: GRACE HOPPER",
        "Hourly rate (£): 25.5",
        "Hours this week: 40",
        "Payslip for Grace Hopper",
        "Hourly rate        25.50",
        "Hours              40.00",
        "Pay             1,020.00",
    )
