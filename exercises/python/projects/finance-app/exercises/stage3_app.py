"""Stage 3: The app

Write the program a person runs, using your modules from stages 1 and 2, which are imported below.

1. Ask for transactions, one at a time, with these three questions:

       Date (YYYY-MM-DD), or Enter to finish:
       Category:
       Amount (£, minus for spending):

   Stop asking when the answer to the date question is empty.
2. Print a report of the transactions. For the five transactions in the stage 3 guide, the report
   is:

       (an empty line)
       Transactions: 5
       Money in: £1,500.00
       Money out: £755.45
       Balance: £744.55
       (an empty line)
       Spending by category:
         rent: £650.00
         food: £80.95
         transport: £24.50
       (an empty line)
       Spending by month:
         2026-03: £730.95
         2026-04: £24.50
       (an empty line)
       Average spend: £188.86

   List the categories from most spent to least, and the months in date order. The average spend
   is the mean of the amounts spent, rounded to the nearest penny. If nothing was spent, print
   "Average spend: nothing spent" for the last line.

Put the questions in one function and the report in another, and call them from a main function
under if __name__ == "__main__":.
"""

import statistics

import stage1_money as money
import stage2_ledger as ledger

# Write your functions below this line.
