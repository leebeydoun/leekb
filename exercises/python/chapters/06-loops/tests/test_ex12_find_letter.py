def test_finds_the_first_n_in_banana(run):
    run("ex12_find_letter", typed="banana\nn\n").should_print(
        "Word: banana", "Letter: n", "The first n is letter 3."
    )


def test_finds_the_first_letter(run):
    run("ex12_find_letter", typed="banana\nb\n").should_print(
        "Word: banana", "Letter: b", "The first b is letter 1."
    )


def test_reports_a_missing_letter(run):
    run("ex12_find_letter", typed="banana\nz\n").should_print(
        "Word: banana", "Letter: z", "There's no z in banana."
    )
