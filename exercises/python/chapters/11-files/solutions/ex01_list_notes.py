"""Exercise 1: List the notes (solution)"""

from pathlib import Path

notes = Path("notes")
count = 0
# glob can give the paths in any order, so sort them first
for path in sorted(notes.glob("*.txt")):
    print(path.name)
    count += 1
print(f"{count} text files")
