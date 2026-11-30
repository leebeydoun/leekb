"""Exercise 5: One line of a receipt (solution)"""

item = input("Item: ")
price = float(input("Price of one (£): "))
quantity = int(input("How many? "))
total = price * quantity
# :.2f shows exactly two decimal places, so 3.5999999999999996 appears as 3.60
print(f"{quantity} x {item} at £{price:.2f} = £{total:.2f}")
