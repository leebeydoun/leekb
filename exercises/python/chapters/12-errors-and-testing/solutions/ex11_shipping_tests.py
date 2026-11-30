"""Exercise 11: Shipping tests (solution)"""

import pytest


def shipping_cost(weight):
    if weight <= 0:
        raise ValueError(f"weight must be more than 0, not {weight}")
    if weight <= 2:
        return 4
    if weight <= 10:
        return 8
    return 15


def test_light_parcel():
    assert shipping_cost(1) == 4


def test_exactly_2_kg_is_light():
    assert shipping_cost(2) == 4


def test_just_over_2_kg_is_medium():
    assert shipping_cost(2.5) == 8


def test_exactly_10_kg_is_medium():
    assert shipping_cost(10) == 8


def test_heavy_parcel():
    assert shipping_cost(11) == 15


def test_zero_weight_is_refused():
    with pytest.raises(ValueError):
        shipping_cost(0)


def test_negative_weight_is_refused():
    with pytest.raises(ValueError):
        shipping_cost(-3)
