def test_prints_the_register(run):
    run("ex01_register").should_print(
        "Amara is here",
        "Ben is here",
        "Chloe is here",
        "Dev is here",
        "4 pupils",
    )


def test_counts_a_new_name(run, workdir):
    program = workdir / "ex01_register.py"
    text = program.read_text(encoding="utf-8")
    program.write_text(text.replace('"Dev"]', '"Dev", "Eli"]'), encoding="utf-8")
    result = run("ex01_register")
    result.should_contain("Eli is here", "5 pupils")
