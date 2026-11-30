def test_tall_enough(run):
    run("ex01_ride_height", typed="130\n").should_print("Height in cm: 130", "Tall enough: True")


def test_exactly_120_is_tall_enough(run):
    run("ex01_ride_height", typed="120\n").should_print("Height in cm: 120", "Tall enough: True")


def test_too_short(run):
    run("ex01_ride_height", typed="119\n").should_print("Height in cm: 119", "Tall enough: False")
