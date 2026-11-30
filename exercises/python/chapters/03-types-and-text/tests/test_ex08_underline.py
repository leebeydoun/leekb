def test_fits_another_title(run, workdir):
    program = workdir / "ex08_underline.py"
    program.write_text(program.read_text().replace('"Shopping list"', '"Jobs for Saturday"'))
    try:
        run("ex08_underline").should_print("Jobs for Saturday", "=================")
    except AssertionError as problem:
        raise AssertionError(f"with the title changed to 'Jobs for Saturday', {problem}") from None


def test_underlines_the_title(run):
    run("ex08_underline").should_print("Shopping list", "=============")
