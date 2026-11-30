"""Exercise 3: Within budget

The list below holds a shop's products, one dictionary per product. Ask "Most you'll spend: " and
turn the answer into a float. Then use a list comprehension to make a list of the names of the
products that cost that much or less, and print each name on its own line. If no product is cheap
enough, print "Nothing costs that little." instead.

For example, if someone types 2.5, the program should print:

    Most you'll spend: 2.5
    pencil
    rubber
    ruler
"""

products = [
    {"name": "pencil", "price": 0.8},
    {"name": "notebook", "price": 3.5},
    {"name": "rubber", "price": 0.5},
    {"name": "ruler", "price": 2.5},
    {"name": "pen set", "price": 6.0},
]

# Write your program below this line.
