"""Exercise 7: Fix the grades (solution)"""


def grade(mark):
    """Return the letter grade for an exam mark."""
    # each return ends the function, so later tests are reached only when earlier ones fail
    if mark >= 70:
        return "A"
    if mark >= 60:
        return "B"
    if mark >= 50:
        return "C"
    return "U"


marks = [72, 55, 38, 64]
grades = []
for mark in marks:
    grades.append(grade(mark))
print(grades)
