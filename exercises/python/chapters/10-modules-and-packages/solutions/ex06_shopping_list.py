"""Exercise 6: Shopping list (solution)"""

from pantry import labels, stock

print("Shopping list")
for name in stock.running_low(stock.levels, 1):
    print(labels.shopping_line(name))
