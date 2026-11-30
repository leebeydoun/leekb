import pytest


@pytest.mark.parametrize(
    "age, ticket",
    [
        ("5", "Child ticket: £5"),
        ("11", "Child ticket: £5"),
        ("12", "Adult ticket: £9"),
        ("64", "Adult ticket: £9"),
        ("65", "Senior ticket: £6"),
        ("90", "Senior ticket: £6"),
    ],
)
def test_ticket_for_each_age(run, age, ticket):
    run("ex02_ticket_price", typed=f"{age}\n").should_print(f"Age: {age}", ticket)
