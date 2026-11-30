def should_print_in_order(result, *expected):
    """Fail unless these whole lines appear in the output, in this order."""
    if result.error:
        raise AssertionError(f"your program stopped with an error: {result.error}")
    remaining = result.lines
    for line in expected:
        if line not in remaining:
            wanted = "\n".join(f"    {line}" for line in expected)
            got = "\n".join(f"    {line}" for line in result.lines) or "    (nothing)"
            raise AssertionError(
                f"your program should print these lines, in this order:\n{wanted}\n"
                f"but it printed\n{got}"
            )
        remaining = remaining[remaining.index(line) + 1 :]


ADD_CONTACTS = (
    "1\nben Ross\n01632 960002\nleeds\n"
    "1\nCy Moss\n01632 960003\nLEEDS\n"
    "1\n Ada King \n01632 960001\nyork\n"
)


def test_shows_the_menu(run):
    should_print_in_order(
        run("stage3_contacts", typed="4\n"),
        "1. Add a contact",
        "2. Search by name",
        "3. List by city",
        "4. Quit",
        "Choose 1 to 4: 4",
        "Goodbye.",
    )


def test_adds_and_lists_by_city(run):
    should_print_in_order(
        run("stage3_contacts", typed=ADD_CONTACTS + "3\n4\n"),
        "Added ben Ross.",
        "Added Cy Moss.",
        "Added Ada King.",
        "Leeds (2): ben Ross, Cy Moss",
        "York (1): Ada King",
        "Goodbye.",
    )


def test_searches_ignoring_capitals(run):
    should_print_in_order(
        run("stage3_contacts", typed=ADD_CONTACTS + "2\nOS\n2\nzed\n4\n"),
        "ben Ross, 01632 960002, Leeds",
        "Cy Moss, 01632 960003, Leeds",
        "No contacts match.",
        "Goodbye.",
    )


def test_refuses_empty_and_repeated_names(run):
    typed = ADD_CONTACTS + "1\n\n1\nada king\n3\n4\n"
    should_print_in_order(
        run("stage3_contacts", typed=typed),
        "A contact needs a name.",
        "ada king is already a contact.",
        "Leeds (2): ben Ross, Cy Moss",
        "Goodbye.",
    )


def test_no_contacts_and_bad_choice(run):
    should_print_in_order(
        run("stage3_contacts", typed="3\n9\n4\n"),
        "No contacts yet.",
        "Please choose a number from 1 to 4.",
        "Goodbye.",
    )
