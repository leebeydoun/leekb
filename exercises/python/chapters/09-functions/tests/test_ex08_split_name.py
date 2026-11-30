def test_split_name(load, expect):
    ex = load("ex08_split_name")
    expect(ex.split_name("Ada King Lovelace"), ("Ada", "Lovelace"), 'split_name("Ada King Lovelace")')
    expect(ex.split_name("Alan Turing"), ("Alan", "Turing"), 'split_name("Alan Turing")')


def test_program_output(run):
    run("ex08_split_name").should_print("Lovelace, Ada", "Hopper, Grace")
