"""Exercise 3: Diary (solution)"""

entry = input("Entry: ")
# mode "a" keeps the diary and adds the new line at the end
with open("diary.txt", "a", encoding="utf-8") as file:
    file.write(f"{entry}\n")

count = 0
with open("diary.txt", encoding="utf-8") as file:
    for line in file:
        count += 1
        print(f"{count}. {line.strip()}")
