def pass_from_51(mark):
    if mark >= 70:
        return "distinction"
    if mark > 50:
        return "pass"
    return "fail"


def pass_from_49(mark):
    if mark >= 70:
        return "distinction"
    if mark >= 49:
        return "pass"
    return "fail"


def distinction_from_71(mark):
    if mark > 70:
        return "distinction"
    if mark >= 50:
        return "pass"
    return "fail"


def distinction_from_69(mark):
    if mark >= 69:
        return "distinction"
    if mark >= 50:
        return "pass"
    return "fail"


BUGS = [
    (pass_from_51, 'gives "fail" for a mark of 50'),
    (pass_from_49, 'gives "pass" for a mark of 49'),
    (distinction_from_71, 'gives "pass" for a mark of 70'),
    (distinction_from_69, 'gives "distinction" for a mark of 69'),
]


def test_checks_pass_for_the_correct_grade(run):
    run("ex10_grade_checks").should_print("All checks passed.")


def test_checks_catch_each_boundary_bug(load, monkeypatch):
    ex = load("ex10_grade_checks")
    for buggy, mistake in BUGS:
        monkeypatch.setattr(ex._module, "grade", buggy)
        try:
            ex.check_grade()
        except AssertionError:
            continue
        raise AssertionError(
            f"check_grade didn't catch a grade function that {mistake}: add a check for that mark"
        )
