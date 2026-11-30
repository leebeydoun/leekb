"""Exercise 7: Fix the grades (debugging exercise)

The grade function should give back the grade for an exam mark:

- "A" for 70 or more
- "B" for 60 to 69
- "C" for 50 to 59
- "U" for anything lower

The program should print one line:

    ['A', 'C', 'U', 'B']

Run it to see what it prints instead. Then change grade so it returns each grade rather than printing
it. Don't change the loop at the bottom.
"""


def grade(mark):
    if mark >= 70:
        print("A")
    elif mark >= 60:
        print("B")
    elif mark >= 50:
        print("C")
    else:
        print("U")


marks = [72, 55, 38, 64]
grades = []
for mark in marks:
    grades.append(grade(mark))
print(grades)
