BANNER = ["====================", "RIVERSIDE HALL", "===================="]


def test_banner_prints_the_three_lines(load, capsys):
    ex = load("ex01_banner")
    ex.banner()
    printed = capsys.readouterr().out.splitlines()
    if printed != BANNER:
        raise AssertionError(f"banner() should print the three banner lines, but it printed {printed}")


def test_program_prints_both_notices(run):
    run("ex01_banner").should_print(
        *BANNER,
        "Yoga on Monday at 6 pm.",
        *BANNER,
        "Choir on Thursday at 7 pm.",
    )
