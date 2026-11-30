def test_shouts_two_words(run):
    run("ex01_shout", typed="hello there\n").should_print(
        "Say something: hello there", "HELLO THERE!!!"
    )


def test_shouts_another_answer(run):
    run("ex01_shout", typed="Python is fun\n").should_print(
        "Say something: Python is fun", "PYTHON IS FUN!!!"
    )
