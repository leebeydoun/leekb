"""Exercise 11: Ask again (solution)"""

answer = input("How old are you? ")
while not answer.isdigit():
    print("Please type your age in digits.")
    answer = input("How old are you? ")
# the loop has ended, so the answer is digits and int() can't fail
age = int(answer)
print(f"In ten years you'll be {age + 10}.")
