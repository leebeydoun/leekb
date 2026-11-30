def should_raise_value_error(percentage, marks, out_of):
    call = f"percentage({marks}, {out_of})"
    try:
        result = percentage(marks, out_of)
    except ValueError:
        return
    except Exception as error:
        raise AssertionError(
            f"{call} should raise ValueError, but it raised {type(error).__name__}"
        ) from None
    raise AssertionError(f"{call} should raise ValueError, but it returned {result!r}")


def test_still_gives_percentages(load, expect):
    ex = load("ex06_percentage")
    expect(ex.percentage(18, 20), 90.0, "percentage(18, 20)")
    expect(ex.percentage(20, 20), 100.0, "percentage(20, 20)")
    expect(ex.percentage(0, 20), 0.0, "percentage(0, 20)")


def test_rejects_out_of_zero_or_less(load):
    ex = load("ex06_percentage")
    should_raise_value_error(ex.percentage, 18, 0)
    should_raise_value_error(ex.percentage, 0, -5)


def test_rejects_negative_marks(load):
    ex = load("ex06_percentage")
    should_raise_value_error(ex.percentage, -1, 20)


def test_rejects_marks_above_out_of(load):
    ex = load("ex06_percentage")
    should_raise_value_error(ex.percentage, 21, 20)
