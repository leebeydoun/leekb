def test_tells_the_story(run):
    run("ex02_story", typed="elephant\ngreen\nParis\n").should_print(
        "An animal: elephant",
        "A colour: green",
        "A place: Paris",
        "The green elephant went to Paris.",
        "Nobody in Paris had seen a green elephant before.",
    )


def test_uses_the_answers_typed(run):
    run("ex02_story", typed="cat\npurple\nLeeds\n").should_print(
        "An animal: cat",
        "A colour: purple",
        "A place: Leeds",
        "The purple cat went to Leeds.",
        "Nobody in Leeds had seen a purple cat before.",
    )
