"""Stage 1: Stock menu (solution)"""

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
