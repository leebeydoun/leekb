"""Exercise 13: Three tries at a PIN (solution)"""

for attempt in range(3):
    pin = input("PIN: ")
    if pin == "4321":
        print("Welcome!")
        break
    print("Wrong PIN.")
else:
    # three tries passed without a break, so every PIN was wrong
    print("Card locked.")
