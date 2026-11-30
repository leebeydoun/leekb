"""Exercise 16: Stock check

A shop keeps its stock in a dictionary, and a day's orders in a list of tuples. Each tuple holds an
item and how many of it were ordered. Go through the orders in turn:

- if there is enough of the item, take the amount off the stock and print "Sent 3 apples"
- otherwise, leave the stock alone and print "Not enough pears: have 1, wanted 2"

After all the orders, print the items that have run out, in alphabetical order, with a comma and a
space between them. The program should print:

    Sent 3 apples
    Not enough pears: have 1, wanted 2
    Sent 4 plums
    Sent 1 pears
    Sent 2 apples
    Out of stock: apples, pears
"""

stock = {"apples": 5, "pears": 1, "plums": 6}
orders = [("apples", 3), ("pears", 2), ("plums", 4), ("pears", 1), ("apples", 2)]

# Write your program below this line.
