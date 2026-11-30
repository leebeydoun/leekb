def test_grade_boundaries(load, expect):
    ex = load("ex07_fix_grades")
    for mark, letter in [(100, "A"), (70, "A"), (69, "B"), (60, "B"), (59, "C"), (50, "C"), (49, "U"), (0, "U")]:
        expect(ex.grade(mark), letter, f"grade({mark})")


def test_program_prints_the_list(run):
    run("ex07_fix_grades").should_print("['A', 'C', 'U', 'B']")
