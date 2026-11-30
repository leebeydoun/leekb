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


def test_shows_the_menu(run):
    should_print_in_order(
        run("stage1_stock_menu", typed="3\n"),
        "",
        "1. Add stock",
        "2. Show stock",
        "3. Quit",
        "Choose 1, 2 or 3: 3",
        "Goodbye.",
    )


def test_adds_stock_and_shows_it_in_order(run):
    typed = "1\nnuts\n12\n1\nbolts\n5\n1\n  Bolts \n3\n2\n3\n"
    should_print_in_order(
        run("stage1_stock_menu", typed=typed),
        "nuts: 12 in stock",
        "bolts: 5 in stock",
        "bolts: 8 in stock",
        "bolts: 8",
        "nuts: 12",
        "Goodbye.",
    )


def test_empty_stock(run):
    should_print_in_order(run("stage1_stock_menu", typed="2\n3\n"), "No stock yet.", "Goodbye.")


def test_rejects_bad_answers(run):
    typed = "1\nbolts\nfive\n1\n\n4\n7\n2\n3\n"
    result = run("stage1_stock_menu", typed=typed)
    should_print_in_order(
        result,
        "Please type a whole number.",
        "The item needs a name.",
        "Please choose 1, 2 or 3.",
        "No stock yet.",
        "Goodbye.",
    )
