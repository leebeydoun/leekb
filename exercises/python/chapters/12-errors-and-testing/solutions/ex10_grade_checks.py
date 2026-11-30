"""Exercise 10: Grade checks (solution)"""


def grade(mark):
    if mark >= 70:
        return "distinction"
    if mark >= 50:
        return "pass"
    return "fail"


def check_grade():
    assert grade(85) == "distinction"
    # each boundary, checked on both sides
    assert grade(49) == "fail"
    assert grade(50) == "pass"
    assert grade(69) == "pass"
    assert grade(70) == "distinction"


check_grade()
print("All checks passed.")
