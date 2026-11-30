import pytest


@pytest.mark.parametrize(
    "total, member, charge",
    [
        ("25.50", "yes", "Delivery: free"),
        ("25.50", "no", "Delivery: £3.50"),
        ("40", "no", "Delivery: free"),
        ("39.99", "no", "Delivery: £3.50"),
        ("60", "yes", "Delivery: free"),
    ],
)
def test_delivery_charge(run, total, member, charge):
    run("ex04_free_delivery", typed=f"{total}\n{member}\n").should_print(
        f"Basket total in £: {total}",
        f"Are you a member? (yes/no): {member}",
        charge,
    )
