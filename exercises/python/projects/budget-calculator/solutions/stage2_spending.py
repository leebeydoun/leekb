"""Stage 2: Spending (solution)"""

# 1. Ask for the monthly pay and the four costs
income = float(input("Monthly take-home pay (£): "))
rent = float(input("Rent (£): "))
bills = float(input("Bills (£): "))
food = float(input("Food (£): "))
transport = float(input("Transport (£): "))

# 2. Add up the costs to get the total spending
spending = rent + bills + food + transport

# 3. Take the total spending away from the pay
left_over = income - spending

# 4. Print an empty line, the heading and the table
print()
print("Monthly budget (£)")
print(f"{'Rent':<16}{rent:>10,.2f}")
print(f"{'Bills':<16}{bills:>10,.2f}")
print(f"{'Food':<16}{food:>10,.2f}")
print(f"{'Transport':<16}{transport:>10,.2f}")
print(f"{'Total spending':<16}{spending:>10,.2f}")
print(f"{'Left over':<16}{left_over:>10,.2f}")
