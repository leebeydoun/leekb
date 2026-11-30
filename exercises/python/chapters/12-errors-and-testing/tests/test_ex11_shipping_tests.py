import pytest


def light_below_2(weight):
    if weight <= 0:
        raise ValueError("weight must be more than 0")
    if weight < 2:
        return 4
    if weight <= 10:
        return 8
    return 15


def medium_below_10(weight):
    if weight <= 0:
        raise ValueError("weight must be more than 0")
    if weight <= 2:
        return 4
    if weight < 10:
        return 8
    return 15


def no_refusal(weight):
    if weight <= 2:
        return 4
    if weight <= 10:
        return 8
    return 15


def heavy_costs_12(weight):
    if weight <= 0:
        raise ValueError("weight must be more than 0")
    if weight <= 2:
        return 4
    if weight <= 10:
        return 8
    return 12


BUGS = [
    (light_below_2, "charges £8 for a parcel of exactly 2 kg"),
    (medium_below_10, "charges £15 for a parcel of exactly 10 kg"),
    (no_refusal, "gives a cost for a weight of 0 instead of raising ValueError"),
    (heavy_costs_12, "charges £12 for a parcel over 10 kg"),
]


def reader_tests(ex):
    names = [name for name in dir(ex._module) if name.startswith("test")]
    if not names:
        raise AssertionError(
            "ex11_shipping_tests.py has no test functions yet: write some whose names start with test_"
        )
    return [(name, getattr(ex._module, name)) for name in names]


def fails(test):
    try:
        test()
    except (Exception, pytest.fail.Exception) as error:
        return error
    return None


def test_your_tests_pass_for_the_correct_function(load):
    ex = load("ex11_shipping_tests")
    for name, test in reader_tests(ex):
        error = fails(test)
        if error is not None:
            raise AssertionError(
                f"{name} fails even though shipping_cost is correct "
                f"({type(error).__name__}: {error}): check what it expects"
            )


def test_your_tests_catch_each_bug(load, monkeypatch):
    ex = load("ex11_shipping_tests")
    tests = reader_tests(ex)
    for buggy, mistake in BUGS:
        monkeypatch.setattr(ex._module, "shipping_cost", buggy)
        if all(fails(test) is None for _, test in tests):
            raise AssertionError(
                f"none of your tests caught a shipping_cost that {mistake}"
            )
