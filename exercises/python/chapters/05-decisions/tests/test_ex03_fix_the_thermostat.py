def test_cold_room(run):
    run("ex03_fix_the_thermostat", typed="17\n").should_print(
        "Room temperature: 17", "Heating on.", "Done."
    )


def test_exactly_19(run):
    run("ex03_fix_the_thermostat", typed="19\n").should_print(
        "Room temperature: 19", "Heating off.", "Done."
    )


def test_warm_room(run):
    run("ex03_fix_the_thermostat", typed="25\n").should_print(
        "Room temperature: 25", "Heating off.", "Done."
    )
