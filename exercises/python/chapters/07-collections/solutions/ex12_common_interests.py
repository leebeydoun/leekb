"""Exercise 12: Common interests (solution)"""

mine = set(input("Your hobbies: ").split())
theirs = set(input("Their hobbies: ").split())

shared = mine & theirs
if len(shared) == 0:
    print("Nothing in common")
else:
    # a set has no order, so sort it before printing
    print("In common: " + ", ".join(sorted(shared)))
