"""Exercise 2: Ticket price

Tickets cost £8 each. This program asks how many tickets the user wants and prints the price, but it
stops with a ValueError if the answer isn't a whole number.

Add a try statement so that a bad answer prints this instead:

    How many tickets? three
    Please type a whole number, such as 3.

A good answer should still print the price:

    How many tickets? 3
    That's £24, please.
"""

answer = input("How many tickets? ")
tickets = int(answer)
print(f"That's £{tickets * 8}, please.")
