def test_palindrome_with_a_capital(run):
    run("ex05_palindrome", typed="Level\n").should_print("Word: Level", "Level is a palindrome")


def test_not_a_palindrome(run):
    run("ex05_palindrome", typed="python\n").should_print(
        "Word: python", "python is not a palindrome"
    )


def test_longer_palindrome(run):
    run("ex05_palindrome", typed="racecar\n").should_print(
        "Word: racecar", "racecar is a palindrome"
    )
