"""Exercise 4: Free delivery (solution)"""

total = float(input("Basket total in £: "))
member = input("Are you a member? (yes/no): ")
# either reason is enough, so the two comparisons are joined with or
if total >= 40 or member == "yes":
    print("Delivery: free")
else:
    print("Delivery: £3.50")
