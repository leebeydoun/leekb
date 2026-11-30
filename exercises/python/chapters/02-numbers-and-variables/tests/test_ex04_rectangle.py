ANSWERS = ["Area: 21", "Perimeter: 20"]


def test_prints_area_and_perimeter(run):
    run("ex04_rectangle").should_print(*ANSWERS)


def test_uses_the_variables(run, workdir):
    if run("ex04_rectangle").lines != ANSWERS:
        return  # the test above explains what to fix first
    program = workdir / "ex04_rectangle.py"
    program.write_text(program.read_text().replace("width = 7", "width = 10"))
    if run("ex04_rectangle").lines != ["Area: 30", "Perimeter: 26"]:
        raise AssertionError(
            "when width is changed to 10, your program should print Area: 30 and Perimeter: 26. "
            "Use the names width and height in your calculations, not the numbers 7 and 3."
        )
