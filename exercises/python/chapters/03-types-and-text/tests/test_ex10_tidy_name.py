def test_tidies_another_name(run, workdir):
    program = workdir / "ex10_tidy_name.py"
    program.write_text(program.read_text().replace('"   gRACE hopper  "', '"  aDA lOVELACE "'))
    try:
        run("ex10_tidy_name").should_print("Ada Lovelace")
    except AssertionError as problem:
        raise AssertionError(f"with typed changed to '  aDA lOVELACE ', {problem}") from None


def test_tidies_the_name(run):
    run("ex10_tidy_name").should_print("Grace Hopper")
