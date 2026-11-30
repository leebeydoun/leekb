def test_ticket_prices(load, expect):
    ex = load("ex10_ticket_checks")
    for age, price in [(0, 5), (15, 5), (16, 9), (40, 9), (64, 9), (65, 6), (66, 6), (90, 6)]:
        expect(ex.ticket_price(age), price, f"ticket_price({age})")


def test_six_checks_all_print_true(run):
    result = run("ex10_ticket_checks")
    if result.error:
        raise AssertionError(f"your program stopped with an error: {result.error}")
    if len(result.lines) < 6:
        raise AssertionError(
            f"your program should print at least six checks, but it printed {len(result.lines)} lines"
        )
    for line in result.lines:
        if line != "True":
            raise AssertionError(f"every check should print True, but one printed {line}")
