def test_all_answers_right(run):
    answers = "".join(f"{7 * number}\n" for number in range(1, 11))
    result = run("stage1_quiz", typed="7\n" + answers)
    result.should_contain("7 x 1 = 7", "7 x 10 = 70", "Right!", "You scored 10 out of 10.")
    if "Not quite" in result.output:
        raise AssertionError("every answer was right, but your program said Not quite")


def test_wrong_answers_get_the_right_one(run):
    # 3 x 2 is answered 5, and 3 x 10 is answered "thirty"
    typed = "3\n3\n5\n9\n12\n15\n18\n21\n24\n27\nthirty\n"
    run("stage1_quiz", typed=typed).should_contain(
        "Not quite. 3 x 2 = 6.", "Not quite. 3 x 10 = 30.", "You scored 8 out of 10."
    )


def test_asks_again_for_the_table(run):
    answers = "".join(f"{5 * number}\n" for number in range(1, 11))
    result = run("stage1_quiz", typed="five\n5\n" + answers)
    result.should_contain(
        "Which times table? five",
        "Please type a whole number.",
        "Which times table? 5",
        "You scored 10 out of 10.",
    )
