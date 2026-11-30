"""How many of each item the cupboard holds."""

levels = {"rice": 2, "pasta": 0, "beans": 5, "oats": 1, "flour": 0}


def running_low(stock, limit):
    """Return the names of the items in stock that have limit or fewer left."""
    return [name for name, count in stock.items() if count <= limit]
