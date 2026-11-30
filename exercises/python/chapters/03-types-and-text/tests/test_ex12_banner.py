def test_fits_another_word(run, workdir):
    program = workdir / "ex12_banner.py"
    program.write_text(program.read_text().replace('"hello"', '"goodbye"'))
    try:
        run("ex12_banner").should_print("+---------+", "| GOODBYE |", "+---------+")
    except AssertionError as problem:
        raise AssertionError(f"with the word changed to 'goodbye', {problem}") from None


def test_prints_the_banner(run):
    run("ex12_banner").should_print("+-------+", "| HELLO |", "+-------+")
