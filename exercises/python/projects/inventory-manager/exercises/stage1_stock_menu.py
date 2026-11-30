"""Stage 1: Stock menu

Write a program that keeps a shop's stock in the dictionary below, with each item's name as a key
and the number in stock as its value. It shows a menu again and again until the user quits:

    (an empty line)
    1. Add stock
    2. Show stock
    3. Quit
    Choose 1, 2 or 3:

1 asks "Item: " and "How many? ". Store the item's name in lowercase, without spaces at either end,
and add the number to any stock already there. Then print the new amount, as in "bolts: 8 in
stock". If the name is empty, print "The item needs a name." If the number isn't made of digits,
print "Please type a whole number." In both cases, leave the stock as it was.

2 prints each item and its amount in alphabetical order, as in "bolts: 8", or "No stock yet." if the
dictionary is empty.

3 prints "Goodbye." and ends the program. Any other answer prints "Please choose 1, 2 or 3."

Here's part of a run, after the user has already added 5 bolts:

    1. Add stock
    2. Show stock
    3. Quit
    Choose 1, 2 or 3: 1
    Item: Bolts
    How many? 3
    bolts: 8 in stock
"""

stock = {}

# Write your menu loop below this line.
