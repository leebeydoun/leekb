"""Stage 2: Guess the number (solution)"""

import random

secret = random.randint(1, 100)
print("I'm thinking of a number from 1 to 100.")

guesses = 0
# 0 can't be the secret, so the loop runs at least once
guess = 0
while guess != secret:
    guess = int(input("Your guess: "))
    guesses += 1
    if guess < secret:
        print("Too low.")
    elif guess > secret:
        print("Too high.")
print(f"Correct! The number was {secret}.")
print(f"Guesses: {guesses}")
