PRICES = {0: 0, 4: 0, 5: 6, 17: 6, 18: 10, 64: 10, 65: 7, 90: 7}


def test_gives_the_right_price_at_each_boundary(load, expect):
    ex = load("ex13_ticket_prices")
    for age, price in PRICES.items():
        expect(ex.ticket_price(age), price, f"ticket_price({age})")


def test_refuses_a_negative_age(load):
    ex = load("ex13_ticket_prices")
    try:
        result = ex.ticket_price(-1)
    except ValueError:
        return
    raise AssertionError(f"ticket_price(-1) should raise ValueError, but it returned {result!r}")
