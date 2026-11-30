"""Exercise 14: Gradebook (solution)"""


def average(marks):
    """Return the mean of the marks to 1 decimal place, or 0 for an empty list."""
    if marks == []:
        # dividing by len(marks) would divide by zero, so handle this case first
        return 0
    return round(sum(marks) / len(marks), 1)


def best_student(students):
    """Return the name of the student with the highest average mark."""
    best = students[0]
    for student in students:
        if average(student["marks"]) > average(best["marks"]):
            best = student
    return best["name"]


def report(students):
    """Return one line for each student, giving their name and average mark."""
    lines = []
    for student in students:
        lines.append(f"{student['name']}: {average(student['marks'])}")
    return lines


students = [
    {"name": "Ada", "marks": [78, 85]},
    {"name": "Ben", "marks": [60, 70, 62]},
    {"name": "Cara", "marks": [91, 84, 90]},
    {"name": "New", "marks": []},
]
for line in report(students):
    print(line)
print(f"Best: {best_student(students)}")
