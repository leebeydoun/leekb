from datetime import date

SAMPLE = [
    ("2026-03-01", "salary", "1500"),
    ("2026-03-03", "rent", "-650"),
    ("2026-03-10", "food", "-42.80"),
    ("2026-03-24", "food", "-38.15"),
    ("2026-04-02", "transport", "-24.50"),
]


def sample(ledger):
    return [ledger.make_transaction(day, category, amount) for day, category, amount in SAMPLE]


def test_make_transaction(load, expect):
    ledger = load("stage2_ledger")
    expect(
        ledger.make_transaction("2026-03-10", "food", "-42.80"),
        {"date": date(2026, 3, 10), "category": "food", "amount": -4280},
        'make_transaction("2026-03-10", "food", "-42.80")',
    )


def test_money_in_and_out(load, expect):
    ledger = load("stage2_ledger")
    transactions = sample(ledger)
    expect(ledger.money_in(transactions), 150000, "money_in for the sample transactions")
    expect(ledger.money_out(transactions), 75545, "money_out for the sample transactions")
    expect(ledger.money_in([]), 0, "money_in([])")
    expect(ledger.money_out([]), 0, "money_out([])")


def test_spending_by_category(load, expect):
    ledger = load("stage2_ledger")
    expect(
        dict(ledger.spending_by_category(sample(ledger))),
        {"rent": 65000, "food": 8095, "transport": 2450},
        "spending_by_category for the sample transactions",
    )


def test_spending_by_month(load, expect):
    ledger = load("stage2_ledger")
    expect(
        dict(ledger.spending_by_month(sample(ledger))),
        {"2026-03": 73095, "2026-04": 2450},
        "spending_by_month for the sample transactions",
    )


def test_running_the_file_prints_only_true(run):
    result = run("stage2_ledger")
    if result.error:
        raise AssertionError(f"your checks stopped with an error: {result.error}")
    if not result.lines:
        raise AssertionError(
            "running stage2_ledger.py should print your checks, but it printed nothing"
        )
    if any(line != "True" for line in result.lines):
        printed = "\n".join(f"    {line}" for line in result.lines)
        raise AssertionError(f"every check should print True, but the checks printed\n{printed}")


def test_importing_the_file_prints_nothing(run):
    # a second program, made just for this test, imports the module
    result = run("uses_ledger", files={"uses_ledger.py": "import stage2_ledger\n"})
    if result.error:
        raise AssertionError(f"importing stage2_ledger stopped with an error: {result.error}")
    if result.lines:
        printed = "\n".join(f"    {line}" for line in result.lines)
        raise AssertionError(
            "importing stage2_ledger should print nothing, but it printed\n"
            f"{printed}\nPut the checks inside an if __name__ == \"__main__\": block"
        )
