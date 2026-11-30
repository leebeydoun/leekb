def test_old_enough_is_not_asked_about_an_adult(run):
    run("ex06_cinema_entry", typed="15\n16\n").should_print(
        "Film rating: 15", "Your age: 16", "Enjoy the film."
    )


def test_exactly_the_rating_is_old_enough(run):
    run("ex06_cinema_entry", typed="18\n18\n").should_print(
        "Film rating: 18", "Your age: 18", "Enjoy the film."
    )


def test_under_12_with_an_adult(run):
    run("ex06_cinema_entry", typed="12\n10\nyes\n").should_print(
        "Film rating: 12",
        "Your age: 10",
        "Is an adult coming with you? (yes/no): yes",
        "Enjoy the film.",
    )


def test_under_12_without_an_adult(run):
    run("ex06_cinema_entry", typed="12\n10\nno\n").should_print(
        "Film rating: 12",
        "Your age: 10",
        "Is an adult coming with you? (yes/no): no",
        "Sorry, this film isn't suitable.",
    )


def test_under_15_is_not_asked_about_an_adult(run):
    run("ex06_cinema_entry", typed="15\n13\n").should_print(
        "Film rating: 15", "Your age: 13", "Sorry, this film isn't suitable."
    )
