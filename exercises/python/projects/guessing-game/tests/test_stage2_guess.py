"""The secret number is random, so these tests type every guess from 1 to 100 in turn. Whatever the
secret is, the game must reach it, and the hints and the count must match where it stopped."""

import re


def play(run, guesses):
    result = run("stage2_guess", typed="".join(f"{guess}\n" for guess in guesses))
    result.should_contain("Correct! The number was ")
    secret = int(re.search(r"Correct! The number was (\d+)\.", result.output).group(1))
    return result, secret


def test_counting_up_ends_with_a_win(run):
    result, secret = play(run, range(1, 101))
    result.should_contain(f"Guesses: {secret}")
    if result.output.count("Too low.") != secret - 1:
        raise AssertionError(
            f"guessing 1, 2, 3 and so on up to {secret}, every guess before {secret} "
            "should get Too low."
        )
    if "Too high." in result.output:
        raise AssertionError("guessing upwards from 1 should never get Too high.")


def test_counting_down_ends_with_a_win(run):
    result, secret = play(run, range(100, 0, -1))
    result.should_contain(f"Guesses: {101 - secret}")
    if result.output.count("Too high.") != 100 - secret:
        raise AssertionError(
            f"guessing 100, 99, 98 and so on down to {secret}, every guess before {secret} "
            "should get Too high."
        )
    if "Too low." in result.output:
        raise AssertionError("guessing downwards from 100 should never get Too low.")
