def test_works_for_another_order(run, workdir):
    program = workdir / "ex13_order_line.py"
    text = program.read_text()
    text = text.replace('"  TEA "', '" Flat White"').replace('"3"', '"4"').replace('"2.50"', '"3.25"')
    program.write_text(text)
    try:
        run("ex13_order_line").should_print("4 x flat white = 13.0")
    except AssertionError as problem:
        raise AssertionError(f"with 4 flat whites at 3.25 each, {problem}") from None


def test_prints_the_order_line(run):
    run("ex13_order_line").should_print("3 x tea = 7.5")
