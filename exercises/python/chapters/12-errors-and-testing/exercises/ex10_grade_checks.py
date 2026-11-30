"""Exercise 10: Grade checks

grade(mark) gives "fail" for a mark below 50, "pass" for a mark from 50 to 69, and "distinction"
for a mark of 70 or more. It's correct, so leave it as it is.

Add assert lines to check_grade so that they would catch a bug at either boundary, such as a grade
function that wrote mark > 50 instead of mark >= 50. Running this file should print
"All checks passed." because grade is correct.

The checker runs your check_grade against this grade function, and then against versions with a
mistake at one of the boundaries. Each of those must make one of your assert lines fail.
"""


def grade(mark):
    if mark >= 70:
        return "distinction"
    if mark >= 50:
        return "pass"
    return "fail"


def check_grade():
    assert grade(85) == "distinction"
    # Add your assert lines below this line.


check_grade()
print("All checks passed.")
