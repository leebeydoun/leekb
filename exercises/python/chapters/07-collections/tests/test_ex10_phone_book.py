def test_known_and_unknown_names(run):
    run("ex10_phone_book", typed="Ada\nZak\nCleo\n\n").should_print(
        "Name: Ada",
        "07700 900123",
        "Name: Zak",
        "No number for Zak",
        "Name: Cleo",
        "07700 900789",
        "Name: ",
    )
