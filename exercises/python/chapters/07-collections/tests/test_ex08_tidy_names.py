def test_tidies_and_sorts(run):
    run("ex08_tidy_names", typed="  zoe, ADA,ben  , Kofi\n").should_print(
        "Names:   zoe, ADA,ben  , Kofi", "Ada, Ben, Kofi, Zoe"
    )


def test_two_names(run):
    run("ex08_tidy_names", typed="mo,al\n").should_print("Names: mo,al", "Al, Mo")
