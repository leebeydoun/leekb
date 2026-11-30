def test_to_fahrenheit(load, expect):
    ex = load("ex12_weather_report")
    expect(ex.to_fahrenheit(0), 32, "to_fahrenheit(0)")
    expect(ex.to_fahrenheit(100), 212, "to_fahrenheit(100)")
    expect(ex.to_fahrenheit(12), 54, "to_fahrenheit(12)")


def test_describe_boundaries(load, expect):
    ex = load("ex12_weather_report")
    for celsius, word in [(-5, "freezing"), (0, "freezing"), (1, "cold"), (9, "cold"), (10, "mild"), (19, "mild"), (20, "warm")]:
        expect(ex.describe(celsius), word, f"describe({celsius})")


def test_report(load, expect):
    ex = load("ex12_weather_report")
    expect(ex.report("Fri", 5), "Fri: 5°C (41°F), cold", 'report("Fri", 5)')


def test_program_output(run):
    run("ex12_weather_report").should_print(
        "Mon: 12°C (54°F), mild",
        "Tue: -2°C (28°F), freezing",
        "Wed: 21°C (70°F), warm",
    )
