"""The secret number is random, so each test types guesses that work whatever it is. If the game is
won early, the guesses left over go to the "Play again?" question, which must keep asking until it
gets y or n."""

import re


def test_seven_guesses_then_the_answer(run):
    result = run("stage3_full_game", typed="1\n2\n3\n4\n5\n6\n7\nn\n")
    result.should_contain("You have 7 guesses.", "Thanks for playing!")
    if "Guess 8" in result.output:
        raise AssertionError("your program asked for an eighth guess, but there are only seven")
    if "Too high." in result.output:
        raise AssertionError("guessing upwards from 1 should never get Too high.")
    won = re.search(r"Correct! You got it on guess (\d+)\.", result.output)
    if won:
        if int(won.group(1)) != result.output.count("Too low.") + 1:
            raise AssertionError("the guess number in the Correct! line doesn't match the guesses")
    else:
        lost = re.search(r"Out of guesses\. The number was (\d+)\.", result.output)
        if not lost or int(lost.group(1)) <= 7:
            raise AssertionError(
                "after seven wrong guesses your program should print "
                "'Out of guesses. The number was ...' with the secret number"
            )


def test_bad_answers_are_asked_again(run):
    result = run("stage3_full_game", typed="ten\n0\n101\n" + "50\n" * 7 + "n\n")
    result.should_contain(
        "Guess 1: ten",
        "Please type a whole number.",
        "Guess 1: 0",
        "Please pick a number from 1 to 100.",
        "Guess 1: 101",
        "Guess 1: 50",
        "Thanks for playing!",
    )


def test_plays_two_rounds(run):
    result = run("stage3_full_game", typed="50\n" * 7 + "y\n" + "50\n" * 7 + "n\n")
    result.should_contain("Play again? (y/n) y", "Thanks for playing!")
    rounds = result.output.count("I'm thinking of a number")
    if rounds != 2:
        raise AssertionError(f"answering y should start a second round, but {rounds} rounds started")
