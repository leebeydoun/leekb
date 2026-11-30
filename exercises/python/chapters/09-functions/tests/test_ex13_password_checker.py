def test_has_digit(load, expect):
    ex = load("ex13_password_checker")
    expect(ex.has_digit("abc1"), True, 'has_digit("abc1")')
    expect(ex.has_digit("7up"), True, 'has_digit("7up")')
    expect(ex.has_digit("abc"), False, 'has_digit("abc")')
    expect(ex.has_digit(""), False, 'has_digit("")')


def test_has_capital(load, expect):
    ex = load("ex13_password_checker")
    expect(ex.has_capital("abC"), True, 'has_capital("abC")')
    expect(ex.has_capital("abc"), False, 'has_capital("abc")')
    expect(ex.has_capital("123"), False, 'has_capital("123")')


def test_problems(load, expect):
    ex = load("ex13_password_checker")
    expect(ex.problems("hello"), ["too short", "no digit", "no capital letter"], 'problems("hello")')
    expect(ex.problems("Sunflower42"), [], 'problems("Sunflower42")')
    expect(ex.problems("Sunflower42", min_length=12), ["too short"], 'problems("Sunflower42", min_length=12)')
    expect(ex.problems("Ab1", min_length=3), [], 'problems("Ab1", min_length=3)')


def test_program_output(run):
    run("ex13_password_checker").should_print(
        "hello:",
        "  - too short",
        "  - no digit",
        "  - no capital letter",
        "Sunflower:",
        "  - no digit",
        "Sunflower42: strong",
    )
