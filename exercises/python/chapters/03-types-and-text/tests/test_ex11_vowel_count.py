def test_counts_another_sentence(run, workdir):
    program = workdir / "ex11_vowel_count.py"
    text = program.read_text().replace('"An Owl Is Under The Old Elm"', '"Ice Cream Out"')
    program.write_text(text)
    try:
        run("ex11_vowel_count").should_print("6")
    except AssertionError as problem:
        raise AssertionError(f"with sentence changed to 'Ice Cream Out', {problem}") from None


def test_counts_the_vowels(run):
    run("ex11_vowel_count").should_print("8")
