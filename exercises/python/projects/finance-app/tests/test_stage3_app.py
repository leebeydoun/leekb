DATE = "Date (YYYY-MM-DD), or Enter to finish: "
CATEGORY = "Category: "
AMOUNT = "Amount (£, minus for spending): "


def typed(*transactions):
    """The answers to type for these transactions, then an empty date to finish."""
    lines = [answer for transaction in transactions for answer in transaction]
    return "\n".join(lines) + "\n\n"


def questions(*transactions):
    """The lines the questions show, with each answer after its question."""
    lines = []
    for day, category, amount in transactions:
        lines += [DATE + day, CATEGORY + category, AMOUNT + amount]
    return lines + [DATE]


WORKED_EXAMPLE = [
    ("2026-03-01", "salary", "1500"),
    ("2026-03-03", "rent", "-650"),
    ("2026-03-10", "food", "-42.80"),
    ("2026-03-24", "food", "-38.15"),
    ("2026-04-02", "transport", "-24.50"),
]


def test_worked_example(run):
    run("stage3_app", typed=typed(*WORKED_EXAMPLE)).should_print(
        *questions(*WORKED_EXAMPLE),
        "",
        "Transactions: 5",
        "Money in: £1,500.00",
        "Money out: £755.45",
        "Balance: £744.55",
        "",
        "Spending by category:",
        "  rent: £650.00",
        "  food: £80.95",
        "  transport: £24.50",
        "",
        "Spending by month:",
        "  2026-03: £730.95",
        "  2026-04: £24.50",
        "",
        "Average spend: £188.86",
    )


def test_months_in_date_order_and_overspending(run):
    entries = [
        ("2026-05-20", "holiday", "-1200"),
        ("2026-04-28", "salary", "900"),
        ("2026-04-30", "books", "-15.99"),
    ]
    run("stage3_app", typed=typed(*entries)).should_print(
        *questions(*entries),
        "",
        "Transactions: 3",
        "Money in: £900.00",
        "Money out: £1,215.99",
        "Balance: -£315.99",
        "",
        "Spending by category:",
        "  holiday: £1,200.00",
        "  books: £15.99",
        "",
        "Spending by month:",
        "  2026-04: £15.99",
        "  2026-05: £1,200.00",
        "",
        "Average spend: £608.00",
    )


def test_no_spending(run):
    entries = [("2026-06-01", "salary", "1500")]
    run("stage3_app", typed=typed(*entries)).should_print(
        *questions(*entries),
        "",
        "Transactions: 1",
        "Money in: £1,500.00",
        "Money out: £0.00",
        "Balance: £1,500.00",
        "",
        "Spending by category:",
        "",
        "Spending by month:",
        "",
        "Average spend: nothing spent",
    )
