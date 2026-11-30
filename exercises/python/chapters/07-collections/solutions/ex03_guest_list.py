"""Exercise 3: Guest list (solution)"""

guests = ["Priya", "Tom", "Yusuf", "Mei"]

name = input("Name: ")
if name in guests:
    print(f"Welcome, {name}!")
else:
    print(f"Sorry, {name} isn't on the list.")
