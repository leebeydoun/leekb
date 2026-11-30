"""Exercise 8: Tidy names (solution)"""

answer = input("Names: ")

names = []
for name in answer.split(","):
    names.append(name.strip().title())

print(", ".join(sorted(names)))
