"""Stage 3: The app (solution)"""

import statistics

import stage1_money as money
import stage2_ledger as ledger


def ask_transactions():
    """Ask for transactions until the date is left empty, and return them in a list."""
    transactions = []
    while True:
        day_text = input("Date (YYYY-MM-DD), or Enter to finish: ")
        if day_text == "":
            break
        category = input("Category: ")
        amount_text = input("Amount (£, minus for spending): ")
        transactions.append(ledger.make_transaction(day_text, category, amount_text))
    return transactions


def print_report(transactions):
    """Print the totals, the spending by category and by month, and the average spend."""
    total_in = ledger.money_in(transactions)
    total_out = ledger.money_out(transactions)
    print()
    print(f"Transactions: {len(transactions)}")
    print(f"Money in: {money.format_money(total_in)}")
    print(f"Money out: {money.format_money(total_out)}")
    print(f"Balance: {money.format_money(total_in - total_out)}")

    print()
    print("Spending by category:")
    # most_common() lists every category, the biggest spend first
    for category, pence in ledger.spending_by_category(transactions).most_common():
        print(f"  {category}: {money.format_money(pence)}")

    print()
    print("Spending by month:")
    by_month = ledger.spending_by_month(transactions)
    # keys like "2026-03" sort into date order
    for month in sorted(by_month):
        print(f"  {month}: {money.format_money(by_month[month])}")

    print()
    spends = [-t["amount"] for t in transactions if t["amount"] < 0]
    if spends:
        average = round(statistics.mean(spends))
        print(f"Average spend: {money.format_money(average)}")
    else:
        print("Average spend: nothing spent")


def main():
    transactions = ask_transactions()
    print_report(transactions)


if __name__ == "__main__":
    main()
