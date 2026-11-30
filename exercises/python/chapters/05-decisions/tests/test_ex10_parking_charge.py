import pytest


@pytest.mark.parametrize(
    "hours, badge, charge",
    [
        ("1", "no", "Charge: £2"),
        ("2", "no", "Charge: £5"),
        ("4", "no", "Charge: £5"),
        ("5", "no", "Charge: £10"),
        ("24", "no", "Charge: £10"),
        ("3", "yes", "Charge: free"),
    ],
)
def test_charge(run, hours, badge, charge):
    run("ex10_parking_charge", typed=f"{hours}\n{badge}\n").should_print(
        f"Hours parked: {hours}", f"Blue badge? (yes/no): {badge}", charge
    )


@pytest.mark.parametrize("hours", ["0", "25", "two", "1.5", ""])
def test_bad_hours_skip_the_badge_question(run, hours):
    run("ex10_parking_charge", typed=f"{hours}\n").should_print(
        f"Hours parked: {hours}", "Type a whole number of hours from 1 to 24."
    )
