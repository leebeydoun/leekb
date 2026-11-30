RULE = "===================="
MENU = [RULE, "CAFE MENU", RULE, "Tea         £2.00", "Coffee      £2.50", "Toast       £1.80", RULE]


def printed_by(function, capsys):
    capsys.readouterr()
    function()
    return capsys.readouterr().out.splitlines()


def test_rule_prints_one_line(load, capsys):
    printed = printed_by(load("ex03_cafe_menu").rule, capsys)
    if printed != [RULE]:
        raise AssertionError(f"rule() should print one line of 20 equals signs, but it printed {printed}")


def test_menu_prints_the_menu(load, capsys):
    printed = printed_by(load("ex03_cafe_menu").menu, capsys)
    if printed != MENU:
        wanted = "\n".join(f"    {line}" for line in MENU)
        got = "\n".join(f"    {line}" for line in printed) or "    (nothing)"
        raise AssertionError(f"menu() should print\n{wanted}\nbut it printed\n{got}")


def test_functions_have_docstrings(load):
    ex = load("ex03_cafe_menu")
    for name in ["rule", "menu"]:
        if not getattr(ex, name).__doc__:
            raise AssertionError(f"{name} should have a docstring as the first line of its body")
