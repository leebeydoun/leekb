def test_converts_a_good_first_answer(run):
    run("ex03_ask_again", typed="125\n").should_print(
        "How many minutes? 125", "That's 2 h 5 min."
    )


def test_asks_again_after_each_bad_answer(run):
    run("ex03_ask_again", typed="an hour\n1.5\n90\n").should_print(
        "How many minutes? an hour",
        "Type a whole number of minutes, such as 45.",
        "How many minutes? 1.5",
        "Type a whole number of minutes, such as 45.",
        "How many minutes? 90",
        "That's 1 h 30 min.",
    )
