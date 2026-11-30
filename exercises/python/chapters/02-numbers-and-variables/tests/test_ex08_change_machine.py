import pytest

ANSWERS = ["50p coins: 3", "20p coins: 1", "10p coins: 1"]


def test_pays_out_180p(run):
    run("ex08_change_machine").should_print(*ANSWERS)


@pytest.mark.parametrize(
    ("amount", "coins"),
    [(170, (3, 1, 0)), (90, (1, 2, 0)), (40, (0, 2, 0))],
)
def test_works_for_other_amounts(run, workdir, amount, coins):
    if run("ex08_change_machine").lines != ANSWERS:
        return  # the test above explains what to fix first
    program = workdir / "ex08_change_machine.py"
    program.write_text(program.read_text().replace("amount = 180", f"amount = {amount}"))
    expected = [f"50p coins: {coins[0]}", f"20p coins: {coins[1]}", f"10p coins: {coins[2]}"]
    if run("ex08_change_machine").lines != expected:
        wanted = ", ".join(expected)
        raise AssertionError(
            f"when amount is changed to {amount}, your program should print {wanted}. "
            "Use amount in your calculations, not the number 180."
        )
