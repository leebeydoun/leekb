"""Stage 3: The full report (solution)"""

# 1. Ask for the monthly pay, the four costs and the savings goal
income = float(input("Monthly take-home pay (£): "))
rent = float(input("Rent (£): "))
bills = float(input("Bills (£): "))
food = float(input("Food (£): "))
transport = float(input("Transport (£): "))
goal = float(input("Savings goal (£): "))

# 2. Work out the total spending and what's left over
spending = rent + bills + food + transport
left_over = income - spending

# 3. Work out each line's share of the pay, as a percentage
rent_share = rent / income * 100
bills_share = bills / income * 100
food_share = food / income * 100
transport_share = transport / income * 100
spending_share = spending / income * 100
left_over_share = left_over / income * 100

# 4. Work out how many months the goal takes
months = goal / left_over

# 5. Print the table, then the sentence about the goal
print()
print(f"{'Item':<16}{'Amount':>10}{'Share':>8}")
print(f"{'Rent':<16}{rent:>10,.2f}{rent_share:>7.1f}%")
print(f"{'Bills':<16}{bills:>10,.2f}{bills_share:>7.1f}%")
print(f"{'Food':<16}{food:>10,.2f}{food_share:>7.1f}%")
print(f"{'Transport':<16}{transport:>10,.2f}{transport_share:>7.1f}%")
print(f"{'Total spending':<16}{spending:>10,.2f}{spending_share:>7.1f}%")
print(f"{'Left over':<16}{left_over:>10,.2f}{left_over_share:>7.1f}%")
print()
print(f"Saving £{left_over:,.2f} a month reaches £{goal:,.2f} in {months:.1f} months.")
