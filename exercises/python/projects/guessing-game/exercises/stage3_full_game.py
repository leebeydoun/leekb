"""Stage 3: The finished game

Copy your stage 2 program here, then change it:

1. Start each round with "I'm thinking of a number from 1 to 100. You have 7 guesses." and a new
   secret number.
2. Ask "Guess 1: ", "Guess 2: " and so on, up to 7 guesses.
3. If an answer isn't made of digits, print "Please type a whole number." and ask again. If it's
   below 1 or above 100, print "Please pick a number from 1 to 100." and ask again. Neither uses
   up a guess.
4. After a wrong guess, print "Too low." or "Too high.". After a right one, print
   "Correct! You got it on guess 3." (with the guess's number) and end the round.
5. After seven wrong guesses, print "Out of guesses. The number was 37." (with the secret number).
6. After each round, ask "Play again? (y/n) ". Ask again, after "Please type y or n.", until the
   answer is y or n. Play another round for y. For n, print "Thanks for playing!" and stop.
"""

import random
