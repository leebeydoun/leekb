def test_prints_each_weekday_and_the_most_common(run):
    run("ex07_birthday_weekdays").should_print(
        "Ada: Friday",
        "Alan: Wednesday",
        "Grace: Thursday",
        "Tim: Tuesday",
        "Linus: Thursday",
        "Margaret: Thursday",
        "Most common: Thursday (3)",
    )
