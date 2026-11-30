"""Stage 3: The finished game (solution)"""

import random

while True:
    secret = random.randint(1, 100)
    print("I'm thinking of a number from 1 to 100. You have 7 guesses.")

    for guess_number in range(1, 8):
        # ask until the answer is a number from 1 to 100
        while True:
            answer = input(f"Guess {guess_number}: ")
            if not answer.isdigit():
                print("Please type a whole number.")
            elif int(answer) < 1 or int(answer) > 100:
                print("Please pick a number from 1 to 100.")
            else:
                break
        guess = int(answer)

        if guess < secret:
            print("Too low.")
        elif guess > secret:
            print("Too high.")
        else:
            print(f"Correct! You got it on guess {guess_number}.")
            break
    else:
        # seven guesses without a break: none was right
        print(f"Out of guesses. The number was {secret}.")

    again = input("Play again? (y/n) ")
    while again != "y" and again != "n":
        print("Please type y or n.")
        again = input("Play again? (y/n) ")
    if again == "n":
        break

print("Thanks for playing!")
