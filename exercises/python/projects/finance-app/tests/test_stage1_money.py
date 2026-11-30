def test_to_pence(load, expect):
    money = load("stage1_money")
    expect(money.to_pence("12.50"), 1250, 'to_pence("12.50")')
    expect(money.to_pence("-3"), -300, 'to_pence("-3")')
    expect(money.to_pence("4.35"), 435, 'to_pence("4.35")')
    expect(money.to_pence("0.1"), 10, 'to_pence("0.1")')


def test_format_money(load, expect):
    money = load("stage1_money")
    expect(money.format_money(1250), "£12.50", "format_money(1250)")
    expect(money.format_money(123456), "£1,234.56", "format_money(123456)")
    expect(money.format_money(-300), "-£3.00", "format_money(-300)")
    expect(money.format_money(5), "£0.05", "format_money(5)")
    expect(money.format_money(0), "£0.00", "format_money(0)")


def test_running_the_file_prints_only_true(run):
    result = run("stage1_money")
    if result.error:
        raise AssertionError(f"your checks stopped with an error: {result.error}")
    if not result.lines:
        raise AssertionError(
            "running stage1_money.py should print your checks, but it printed nothing"
        )
    if any(line != "True" for line in result.lines):
        printed = "\n".join(f"    {line}" for line in result.lines)
        raise AssertionError(f"every check should print True, but the checks printed\n{printed}")


def test_importing_the_file_prints_nothing(run):
    # a second program, made just for this test, imports the module
    result = run("uses_money", files={"uses_money.py": "import stage1_money\n"})
    if result.error:
        raise AssertionError(f"importing stage1_money stopped with an error: {result.error}")
    if result.lines:
        printed = "\n".join(f"    {line}" for line in result.lines)
        raise AssertionError(
            "importing stage1_money should print nothing, but it printed\n"
            f"{printed}\nPut the checks inside an if __name__ == \"__main__\": block"
        )
