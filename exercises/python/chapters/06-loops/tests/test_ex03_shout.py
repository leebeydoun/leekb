def test_shouts_each_word_until_stop(run):
    run("ex03_shout", typed="hello\nthere\nstop\n").should_print(
        "Word (or stop): hello",
        "HELLO",
        "Word (or stop): there",
        "THERE",
        "Word (or stop): stop",
        "Bye!",
    )


def test_stops_straight_away(run):
    run("ex03_shout", typed="stop\n").should_print("Word (or stop): stop", "Bye!")
