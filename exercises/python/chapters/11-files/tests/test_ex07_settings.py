import json


def saved_settings(result):
    text = (result.folder / "settings.json").read_text(encoding="utf-8")
    return json.loads(text)


def test_stores_a_new_theme(run, expect):
    result = run("ex07_settings", typed="dark\n")
    result.should_print("Theme (light or dark): dark", "Run 1: dark theme")
    expect(
        saved_settings(result),
        {"theme": "dark", "font_size": 12, "runs": 1},
        "the saved settings",
    )


def test_keeps_the_theme_for_other_answers(run, expect):
    result = run("ex07_settings", typed="blue\n")
    result.should_print("Theme (light or dark): blue", "Keeping light", "Run 1: light theme")
    expect(
        saved_settings(result),
        {"theme": "light", "font_size": 12, "runs": 1},
        "the saved settings",
    )


def test_counts_on_from_the_saved_runs(run):
    settings = '{"theme": "dark", "font_size": 14, "runs": 41}'
    result = run("ex07_settings", typed="green\n", files={"settings.json": settings})
    result.should_print("Theme (light or dark): green", "Keeping dark", "Run 42: dark theme")
