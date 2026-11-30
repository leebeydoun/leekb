"""Exercise 14: Gradebook

Each record in students is a dictionary with a name and a list of marks. Fill in three functions.
Each one returns its answer and prints nothing.

- average(marks) returns the mean of a list of marks, rounded to 1 decimal place with round(). An
  empty list has no mean, so return 0 for it.
- best_student(students) returns the name of the student with the highest average. If two are
  level, return the one who comes first in the list.
- report(students) returns a list of strings, one for each student, such as "Ada: 81.5".

With all three working, the program prints:

    Ada: 81.5
    Ben: 64.0
    Cara: 88.3
    New: 0
    Best: Cara
"""


def average(marks):
    pass


def best_student(students):
    pass


def report(students):
    pass


students = [
    {"name": "Ada", "marks": [78, 85]},
    {"name": "Ben", "marks": [60, 70, 62]},
    {"name": "Cara", "marks": [91, 84, 90]},
    {"name": "New", "marks": []},
]
for line in report(students):
    print(line)
print(f"Best: {best_student(students)}")
