def test_prints_each_day(run):
    run("ex03_weather_report").should_print(
        "Mon: 18°C is 64.4°F",
        "Tue: 21.5°C is 70.7°F",
        "Wed: 15°C is 59.0°F",
    )
