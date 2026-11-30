"""Stage 1: Income (solution)"""

# 1. Ask for the monthly take-home pay
monthly = float(input("Monthly take-home pay (£): "))

# 2. Work out the yearly pay
yearly = monthly * 12

# 3. Work out the weekly pay
weekly = yearly / 52

# 4. Print both amounts
print(f"Yearly: £{yearly:,.2f}")
print(f"Weekly: £{weekly:,.2f}")
