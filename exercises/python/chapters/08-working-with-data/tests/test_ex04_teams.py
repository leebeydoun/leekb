def test_prints_each_team(run):
    run("ex04_teams").should_print(
        "Falcons (3): Priya, Tom, Jo",
        "Owls (2): Sam, Mei",
        "Wolves (3): Ali, Kate, Leo",
    )
