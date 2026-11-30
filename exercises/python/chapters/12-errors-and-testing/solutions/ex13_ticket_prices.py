"""Exercise 13: Ticket prices (solution)"""

import pytest


def ticket_price(age):
    if age < 0:
        raise ValueError(f"age can't be negative, but it was {age}")
    if age < 5:
        return 0
    # 17-year-olds pay the child price, so the adult price starts at 18
    if age < 18:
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
