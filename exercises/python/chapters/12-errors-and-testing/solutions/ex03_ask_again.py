"""Exercise 3: Ask again (solution)"""

while True:
    answer = input("How many minutes? ")
    try:
        minutes = int(answer)
        break
    except ValueError:
        print("Type a whole number of minutes, such as 45.")

print(f"That's {minutes // 60} h {minutes % 60} min.")
