def test_label_holds_the_address(load, expect):
    exercise = load("ex05_address_label")
    expect(exercise.label, "Ada Lovelace\n12 St James's Square\nLondon", "the variable label")


def test_prints_the_label_twice(run):
    address = ["Ada Lovelace", "12 St James's Square", "London"]
    run("ex05_address_label").should_print(*address, "", *address)
