def test_accepts_a_good_answer(run):
    run("ex11_ask_age", typed="30\n").should_print(
        "How old are you? 30", "In ten years you'll be 40."
    )


def test_asks_again_until_the_answer_is_digits(run):
    run("ex11_ask_age", typed="thirty\n-3\n36\n").should_print(
        "How old are you? thirty",
        "Please type your age in digits.",
        "How old are you? -3",
        "Please type your age in digits.",
        "How old are you? 36",
        "In ten years you'll be 46.",
    )
