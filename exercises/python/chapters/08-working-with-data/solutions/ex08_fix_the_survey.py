"""Exercise 8: Fix the survey (solution)"""

answers = ["Red", "blue", "red", "green", "Blue", "RED", "green"]

counts = {}
for answer in answers:
    # 1. lower() makes "Red", "red" and "RED" one colour
    colour = answer.lower()
    # 2. get(colour, 0) starts each new colour at 0, where counts[colour] += 1 raised KeyError
    counts[colour] = counts.get(colour, 0) + 1

# 3. reverse=True also put ties in reverse alphabetical order; negative counts keep them A to Z
pairs = sorted([(-count, colour) for colour, count in counts.items()])
for minus_count, colour in pairs:
    print(f"{colour}: {-minus_count}")
