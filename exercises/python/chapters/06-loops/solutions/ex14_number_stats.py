"""Exercise 14: Number summary (solution)"""

count = 0
total = 0
# isdigit lets through only whole numbers of 0 or more, so 0 is a safe starting value here
largest = 0
while True:
    answer = input("Number (blank to finish): ")
    if answer == "":
        break
    if not answer.isdigit():
        print("Whole numbers only.")
        continue
    number = int(answer)
    count += 1
    total += number
    if number > largest:
        largest = number

if count == 0:
    print("You didn't type any numbers.")
else:
    print(f"You typed {count} numbers.")
    print(f"Total: {total}")
    print(f"Largest: {largest}")
