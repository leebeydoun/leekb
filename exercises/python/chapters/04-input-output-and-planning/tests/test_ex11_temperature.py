def test_a_warm_day(run):
    run("ex11_temperature", typed="20\n").should_print(
        "Temperature in Celsius: 20", "20.0°C is 68.0°F"
    )


def test_a_fever(run):
    run("ex11_temperature", typed="37.5\n").should_print(
        "Temperature in Celsius: 37.5", "37.5°C is 99.5°F"
    )


def test_where_the_scales_meet(run):
    run("ex11_temperature", typed="-40\n").should_print(
        "Temperature in Celsius: -40", "-40.0°C is -40.0°F"
    )
