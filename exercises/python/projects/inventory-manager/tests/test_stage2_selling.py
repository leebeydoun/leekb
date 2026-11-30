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


ADD_STOCK = "1\nbolts\n4\n1\nnuts\n12\n1\nwashers\n3\n"


def test_shows_the_new_menu(run):
    should_print_in_order(
        run("stage2_selling", typed="5\n"),
        "1. Add stock",
        "2. Sell",
        "3. Show stock",
        "4. Low stock",
        "5. Quit",
        "Choose 1 to 5: 5",
        "Goodbye.",
    )


def test_sells_stock(run):
    typed = ADD_STOCK + "2\nBolts\n3\n3\n5\n"
    should_print_in_order(
        run("stage2_selling", typed=typed),
        "bolts: 1 left",
        "bolts: 1",
        "nuts: 12",
        "washers: 3",
        "Total: 16 items",
        "Goodbye.",
    )


def test_refuses_bad_sales(run):
    typed = ADD_STOCK + "2\nhammers\n2\nbolts\n10\n2\nbolts\nlots\n3\n5\n"
    should_print_in_order(
        run("stage2_selling", typed=typed),
        "There's no hammers in stock.",
        "Only 4 bolts left.",
        "Please type a whole number.",
        "bolts: 4",
        "Total: 19 items",
        "Goodbye.",
    )


def test_low_stock_fewest_first(run):
    result = run("stage2_selling", typed=ADD_STOCK + "1\nclips\n3\n4\n5\n")
    should_print_in_order(
        result,
        "Choose 1 to 5: 4",
        "clips: 3",
        "washers: 3",
        "bolts: 4",
        "Goodbye.",
    )
    if "nuts: 12" in result.lines:
        raise AssertionError("the low stock report should leave out nuts, which has 12 in stock")


def test_nothing_low_and_no_stock(run):
    typed = "4\n3\n6\n5\n"
    should_print_in_order(
        run("stage2_selling", typed=typed),
        "Nothing is running low.",
        "No stock yet.",
        "Total: 0 items",
        "Please choose a number from 1 to 5.",
        "Goodbye.",
    )
