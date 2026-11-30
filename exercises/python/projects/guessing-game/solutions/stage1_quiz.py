"""Stage 1: Times-table quiz (solution)"""

answer = input("Which times table? ")
while not answer.isdigit():
    print("Please type a whole number.")
    answer = input("Which times table? ")
table = int(answer)

score = 0
for number in range(1, 11):
    right = table * number
    reply = input(f"{table} x {number} = ")
    # compare strings, so a reply like "fourteen" is wrong instead of an error from int()
    if reply == str(right):
        print("Right!")
        score += 1
    else:
        print(f"Not quite. {table} x {number} = {right}.")
print(f"You scored {score} out of 10.")
