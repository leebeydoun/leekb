ANSWERS = ["Total minutes: 128", "That is 2 hours and 8 minutes"]


def test_prints_the_cooking_time(run):
    run("ex07_cooking_time").should_print(*ANSWERS)


def test_works_for_another_weight(run, workdir):
    if run("ex07_cooking_time").lines != ANSWERS:
        return  # the test above explains what to fix first
    program = workdir / "ex07_cooking_time.py"
    program.write_text(program.read_text().replace("weight_grams = 2400", "weight_grams = 3000"))
    if run("ex07_cooking_time").lines != ["Total minutes: 155", "That is 2 hours and 35 minutes"]:
        raise AssertionError(
            "when weight_grams is changed to 3000, your program should print Total minutes: 155 "
            "and That is 2 hours and 35 minutes. Use weight_grams in your calculation, not the "
            "number 2400."
        )
