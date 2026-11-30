"""Stage 2: Selling and reports

This file starts with the finished stage 1. Change it so the menu reads:

    (an empty line)
    1. Add stock
    2. Sell
    3. Show stock
    4. Low stock
    5. Quit
    Choose 1 to 5:

1 adds stock as before. 5 prints "Goodbye." and ends the program, and any answer that isn't 1 to 5
prints "Please choose a number from 1 to 5."

2 asks "Item: " and tidies the name as 1 does. If the item isn't in the stock dictionary, print
"There's no hammers in stock." with the item's name, and go back to the menu without asking for a
number. Otherwise ask "How many? ". Print "Please type a whole number." for an answer that isn't
made of digits, and "Only 4 bolts left." if the user asks for more than there are. Otherwise take
the number away from the stock and print the amount left, as in "bolts: 1 left".

3 shows the stock as before, then a last line with the total number of items, as in "Total: 13
items". With no stock it prints "No stock yet." and then "Total: 0 items".

4 prints the items with fewer than 5 in stock, fewest first, as in "bolts: 1". Items with the same
amount go in alphabetical order. If no item is that low, print "Nothing is running low."
"""

stock = {}

while True:
    print()
    print("1. Add stock")
    print("2. Show stock")
    print("3. Quit")
    choice = input("Choose 1, 2 or 3: ").strip()

    if choice == "1":
        item = input("Item: ").strip().lower()
        amount = input("How many? ").strip()
        if item == "":
            print("The item needs a name.")
        elif not amount.isdigit():
            print("Please type a whole number.")
        else:
            stock[item] = stock.get(item, 0) + int(amount)
            print(f"{item}: {stock[item]} in stock")
    elif choice == "2":
        if len(stock) == 0:
            print("No stock yet.")
        for item in sorted(stock):
            print(f"{item}: {stock[item]}")
    elif choice == "3":
        print("Goodbye.")
        break
    else:
        print("Please choose 1, 2 or 3.")
