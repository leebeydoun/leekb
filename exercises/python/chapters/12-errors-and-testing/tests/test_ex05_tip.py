def test_prints_the_tip_for_a_number(run):
    run("ex05_tip", typed="45\n").should_print(
        "Bill in pounds: 45", "A 10% tip is £4.50.", "Thank you for visiting."
    )


def test_works_with_pence(run):
    run("ex05_tip", typed="12.80\n").should_print(
        "Bill in pounds: 12.80", "A 10% tip is £1.28.", "Thank you for visiting."
    )


def test_explains_a_bad_answer_and_still_says_thank_you(run):
    run("ex05_tip", typed="lots\n").should_print(
        "Bill in pounds: lots", "That isn't an amount of money.", "Thank you for visiting."
    )
