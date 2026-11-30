"""Exercise 2: Ticket price (solution)"""

answer = input("How many tickets? ")
try:
    tickets = int(answer)
    print(f"That's £{tickets * 8}, please.")
except ValueError:
    print("Please type a whole number, such as 3.")
