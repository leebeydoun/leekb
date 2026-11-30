"""Exercise 4: Read the notes (solution)"""

try:
    with open("notes.txt") as file:
        for line in file:
            print(f"- {line.strip()}")
except FileNotFoundError:
    print("No notes yet.")
