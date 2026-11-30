"""Stage 2: Selling and reports (solution)"""

stock = {}

while True:
    print()
    print("1. Add stock")
    print("2. Sell")
    print("3. Show stock")
    print("4. Low stock")
    print("5. Quit")
    choice = input("Choose 1 to 5: ").strip()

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
        item = input("Item: ").strip().lower()
        if item not in stock:
            print(f"There's no {item} in stock.")
        else:
            amount = input("How many? ").strip()
            if not amount.isdigit():
                print("Please type a whole number.")
            elif int(amount) > stock[item]:
                print(f"Only {stock[item]} {item} left.")
            else:
                stock[item] = stock[item] - int(amount)
                print(f"{item}: {stock[item]} left")
    elif choice == "3":
        if len(stock) == 0:
            print("No stock yet.")
        for item in sorted(stock):
            print(f"{item}: {stock[item]}")
        print(f"Total: {sum(stock.values())} items")
    elif choice == "4":
        # (count, item) tuples sort by count first, then by name when counts tie
        low = sorted([(count, item) for item, count in stock.items() if count < 5])
        if len(low) == 0:
            print("Nothing is running low.")
        for count, item in low:
            print(f"{item}: {count}")
    elif choice == "5":
        print("Goodbye.")
        break
    else:
        print("Please choose a number from 1 to 5.")
