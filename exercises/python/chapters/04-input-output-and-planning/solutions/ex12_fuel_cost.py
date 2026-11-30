"""Exercise 12: The cost of a journey (solution)"""

# 1. Ask for the journey length, the car's miles per gallon and the price of a litre
miles = float(input("Journey length (miles): "))
miles_per_gallon = float(input("Miles per gallon: "))
price = float(input("Fuel price per litre (£): "))

# 2. Work out the gallons: the miles divided by the miles per gallon
gallons = miles / miles_per_gallon

# 3. Turn the gallons into litres
litres = gallons * 4.546

# 4. Work out the cost: the litres times the price of a litre
cost = litres * price

# 5. Print the litres and the cost
print(f"Fuel needed: {litres:.1f} litres")
print(f"Cost: £{cost:.2f}")
