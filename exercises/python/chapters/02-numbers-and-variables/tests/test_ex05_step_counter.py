ANSWERS = ["After Monday: 4200", "After Tuesday: 10300", "After Wednesday: 15600"]


def test_prints_the_running_total(run):
    run("ex05_step_counter").should_print(*ANSWERS)


def test_uses_augmented_assignment(run, workdir):
    if run("ex05_step_counter").lines != ANSWERS:
        return  # the test above explains what to fix first
    if "steps +=" not in (workdir / "ex05_step_counter.py").read_text():
        raise AssertionError("use steps += to add each day's steps to the total")
