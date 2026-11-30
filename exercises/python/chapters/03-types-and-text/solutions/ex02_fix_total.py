"""Exercise 2: Fix the total (solution)"""

price_a = "3.50"
price_b = "1.25"
# The prices are strings, so + joined them. Converting each one to a float adds them instead.
total = float(price_a) + float(price_b)
print(total)
