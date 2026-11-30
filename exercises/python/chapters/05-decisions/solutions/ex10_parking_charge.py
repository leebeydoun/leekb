"""Exercise 10: Parking charge (solution)"""

answer = input("Hours parked: ")
if not answer.isdigit() or not 1 <= int(answer) <= 24:
    # or stops at the first True, so int only runs on an answer made of digits
    print("Type a whole number of hours from 1 to 24.")
else:
    hours = int(answer)
    badge = input("Blue badge? (yes/no): ")
    if badge == "yes":
        print("Charge: free")
    elif hours == 1:
        print("Charge: £2")
    elif hours <= 4:
        print("Charge: £5")
    else:
        print("Charge: £10")
