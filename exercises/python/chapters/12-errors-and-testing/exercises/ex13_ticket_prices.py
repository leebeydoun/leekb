"""Exercise 13: Ticket prices (debugging exercise)

ticket_price(age) should give the price of a cinema ticket in pounds:

- free (0) for children under 5
- £6 from 5 up to and including 17
- £10 from 18 up to and including 64
- £7 from 65 upwards

It should raise ValueError for a negative age. The tests below the function check all of this, and
some of them fail. Run them from inside this folder:

    cd chapters/12-errors-and-testing/exercises
    uv run pytest ex13_ticket_prices.py

Read each failure, then fix the function so that every test passes. Don't change the tests.
"""

import pytest


def ticket_price(age):
    if age < 5:
        return 0
    if age < 17:
        return 6
    if age < 65:
        return 10
    return 7


def test_under_five_is_free():
    assert ticket_price(4) == 0


def test_five_pays_child_price():
    assert ticket_price(5) == 6


def test_seventeen_pays_child_price():
    assert ticket_price(17) == 6


def test_eighteen_pays_adult_price():
    assert ticket_price(18) == 10


def test_sixty_four_pays_adult_price():
    assert ticket_price(64) == 10


def test_sixty_five_pays_senior_price():
    assert ticket_price(65) == 7


def test_negative_age_is_refused():
    with pytest.raises(ValueError):
        ticket_price(-1)
