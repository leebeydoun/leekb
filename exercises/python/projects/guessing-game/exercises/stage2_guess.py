"""Stage 2: Guess the number

The program below picks a secret number from 1 to 100. Finish it:

1. Keep asking "Your guess: " until the user guesses the secret number.
2. After a wrong guess, print "Too low." or "Too high.".
3. When the guess is right, print "Correct! The number was 37." (with the secret number), then
   the number of guesses, as in "Guesses: 6".
"""

import random

secret = random.randint(1, 100)
print("I'm thinking of a number from 1 to 100.")
