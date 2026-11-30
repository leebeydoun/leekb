def test_prints_the_welcome_twice(run):
    run("ex02_fix_welcome").should_print(
        "Welcome to the quiz!",
        "Answer each question with a number.",
        "Welcome to the quiz!",
        "Answer each question with a number.",
    )
