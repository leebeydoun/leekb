"""Exercise 8: The first multiple (solution)"""

divisor = int(input("Divide by: "))
for number in range(100, 200):
    if number % divisor == 0:
        print(f"The first is {number}.")
        break
else:
    # only reached when the loop ran to the end without a break
    print("There isn't one from 100 to 199.")
