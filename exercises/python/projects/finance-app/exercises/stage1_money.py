"""Stage 1: Money

Make this file a module with two functions for amounts of money. The app keeps every amount as a
whole number of pence, so adding amounts up never gives a rounding error.

- to_pence(text) takes an amount in pounds, typed as a string, and returns it in pence as an int.
  to_pence("12.50") gives 1250, to_pence("-3") gives -300 and to_pence("4.35") gives 435.
- format_money(pence) returns an amount in pence as a string in pounds, with a £ sign, commas
  between thousands and two decimal places. format_money(1250) gives "£12.50",
  format_money(123456) gives "£1,234.56" and format_money(-300) gives "-£3.00".

At the bottom, add an if __name__ == "__main__": block of checks, each printing True when a
function gives the answer you expect. Running this file should print only True lines. Importing it
should print nothing.
"""

# Write your two functions below this line, then the checks.
