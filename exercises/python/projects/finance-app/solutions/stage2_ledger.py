"""Stage 2: The ledger (solution)"""

from collections import Counter
from datetime import date

import stage1_money as money


def make_transaction(day_text, category, amount_text):
    """Return a transaction made from a date, a category and an amount, all typed as strings."""
    return {
        "date": date.fromisoformat(day_text),
        "category": category,
        "amount": money.to_pence(amount_text),
    }


def money_in(transactions):
    """Return the total of the money coming in, in pence."""
    return sum([t["amount"] for t in transactions if t["amount"] > 0])


def money_out(transactions):
    """Return the total spent, in pence, as a positive number."""
    return -sum([t["amount"] for t in transactions if t["amount"] < 0])


def spending_by_category(transactions):
    """Return a Counter of the pence spent in each category."""
    spent = Counter()
    for t in transactions:
        if t["amount"] < 0:
            spent[t["category"]] += -t["amount"]
    return spent


def spending_by_month(transactions):
    """Return a Counter of the pence spent in each month, with keys like "2026-03"."""
    spent = Counter()
    for t in transactions:
        if t["amount"] < 0:
            spent[t["date"].strftime("%Y-%m")] += -t["amount"]
    return spent


if __name__ == "__main__":
    sample = [
        make_transaction("2026-03-01", "salary", "1500"),
        make_transaction("2026-03-10", "food", "-42.80"),
        make_transaction("2026-04-02", "food", "-10"),
    ]
    print(sample[1] == {"date": date(2026, 3, 10), "category": "food", "amount": -4280})
    print(money_in(sample) == 150000)
    print(money_out(sample) == 5280)
    print(spending_by_category(sample) == {"food": 5280})
    print(spending_by_month(sample) == {"2026-03": 4280, "2026-04": 1000})
    print(money_out([]) == 0)
