def test_to_fahrenheit(load, expect):
    module = load("ex02_temperature")
    expect(module.to_fahrenheit(100), 212.0, "to_fahrenheit(100)")
    expect(module.to_fahrenheit(0), 32.0, "to_fahrenheit(0)")
    expect(module.to_fahrenheit(-40), -40.0, "to_fahrenheit(-40)")


def test_to_celsius(load, expect):
    module = load("ex02_temperature")
    expect(module.to_celsius(212), 100.0, "to_celsius(212)")
    expect(module.to_celsius(32), 0.0, "to_celsius(32)")


def test_running_the_file_prints_the_checks(run):
    run("ex02_temperature").should_print("212.0", "100.0", "-40.0")


def test_importing_the_file_prints_nothing(run):
    # a second program, made just for this test, imports the module
    result = run("uses_temperature", files={"uses_temperature.py": "import ex02_temperature\n"})
    if result.error:
        raise AssertionError(f"importing ex02_temperature stopped with an error: {result.error}")
    if result.lines:
        printed = "\n".join(f"    {line}" for line in result.lines)
        raise AssertionError(
            "importing ex02_temperature should print nothing, but it printed\n"
            f"{printed}\nPut the checks inside an if __name__ == \"__main__\": block"
        )
