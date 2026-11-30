def printed_lines(capsys):
    return capsys.readouterr().out.splitlines()


def test_country_defaults_to_uk(load, capsys):
    ex = load("ex04_shipping_label")
    capsys.readouterr()
    ex.label("Sam Jones", "3 High Street", "York")
    printed = printed_lines(capsys)
    wanted = ["Sam Jones", "3 High Street", "York", "UK"]
    if printed != wanted:
        raise AssertionError(
            f'label("Sam Jones", "3 High Street", "York") should print {wanted}, but it printed {printed}'
        )


def test_country_can_be_given(load, capsys):
    ex = load("ex04_shipping_label")
    capsys.readouterr()
    ex.label("Mo Ali", "8 Rue Haute", "Lyon", country="France")
    printed = printed_lines(capsys)
    wanted = ["Mo Ali", "8 Rue Haute", "Lyon", "France"]
    if printed != wanted:
        raise AssertionError(
            f'label("Mo Ali", "8 Rue Haute", "Lyon", country="France") should print {wanted}, '
            f"but it printed {printed}"
        )


def test_program_prints_both_labels(run):
    run("ex04_shipping_label").should_print(
        "Ada Lovelace",
        "12 Mill Lane",
        "Leeds",
        "UK",
        "Grace Hopper",
        "1 Harbour Road",
        "Arlington",
        "USA",
    )
