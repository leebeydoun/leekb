def test_event_in_the_future(run):
    run("ex04_days_until", typed="2026-11-30\n2026-12-25\n").should_print(
        "Today's date (YYYY-MM-DD): 2026-11-30",
        "Event date (YYYY-MM-DD): 2026-12-25",
        "It falls on a Friday.",
        "Days to go: 25",
    )


def test_event_next_year(run):
    run("ex04_days_until", typed="2026-12-31\n2027-01-02\n").should_print(
        "Today's date (YYYY-MM-DD): 2026-12-31",
        "Event date (YYYY-MM-DD): 2027-01-02",
        "It falls on a Saturday.",
        "Days to go: 2",
    )


def test_event_today(run):
    run("ex04_days_until", typed="2026-03-14\n2026-03-14\n").should_print(
        "Today's date (YYYY-MM-DD): 2026-03-14",
        "Event date (YYYY-MM-DD): 2026-03-14",
        "It falls on a Saturday.",
        "That's today!",
    )


def test_event_in_the_past(run):
    run("ex04_days_until", typed="2026-03-14\n2026-03-11\n").should_print(
        "Today's date (YYYY-MM-DD): 2026-03-14",
        "Event date (YYYY-MM-DD): 2026-03-11",
        "It falls on a Wednesday.",
        "That was 3 days ago.",
    )
