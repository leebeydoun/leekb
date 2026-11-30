"""Exercise 1: Temperatures (solution)"""

celsius = [14, 17, 20, 22, 15, 23, 19]

fahrenheit = [round(c * 9 / 5 + 32, 1) for c in celsius]
print(fahrenheit)

warm = [c for c in celsius if c >= 20]
print(warm)
