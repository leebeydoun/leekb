def test_prints_the_averages(run):
    run("ex13_gradebook").should_print(
        "Ada: 81.0", "Ben: 67.3", "Cleo: 88.5", "Top student: Cleo"
    )


def test_new_student_can_top_the_list(run, workdir):
    program = workdir / "ex13_gradebook.py"
    text = program.read_text(encoding="utf-8")
    new_student = '{"name": "Dev", "scores": [95, 91]},\n]'
    program.write_text(text.replace("[92, 85]},\n]", "[92, 85]},\n    " + new_student), encoding="utf-8")
    run("ex13_gradebook").should_contain("Dev: 93.0", "Top student: Dev")
