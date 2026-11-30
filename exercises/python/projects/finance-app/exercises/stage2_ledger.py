"""Stage 2: The ledger

Make this file a module for working with a list of transactions. Each transaction is a dictionary
like this one, for £42.80 spent on food on 10 March 2026:

    {"date": date(2026, 3, 10), "category": "food", "amount": -4280}

Money coming in has a positive amount, and money spent has a negative one. Amounts are in pence.
Write these five functions, using the money module from stage 1, which is imported below:

- make_transaction(day_text, category, amount_text) returns a transaction from three strings.
  make_transaction("2026-03-10", "food", "-42.80") returns the dictionary above.
- money_in(transactions) returns the total of the positive amounts, in pence.
- money_out(transactions) returns the total spent, in pence, as a positive number.
- spending_by_category(transactions) returns a Counter of the pence spent in each category, as
  positive numbers. Money coming in isn't included.
- spending_by_month(transactions) returns a Counter of the pence spent in each month, with keys
  like "2026-03". date.strftime("%Y-%m") gives a date's month in that form.

At the bottom, add an if __name__ == "__main__": block of checks, as in stage 1. Running this file
should print only True lines, and importing it should print nothing.
"""

from collections import Counter
from datetime import date

import stage1_money as money

# Write your functions below this line, then the checks.
