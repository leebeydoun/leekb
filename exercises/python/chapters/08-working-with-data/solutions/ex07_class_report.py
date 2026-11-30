"""Exercise 7: Class report (solution)"""

students = [
    {"name": "Ada", "form": "7A", "mark": 81},
    {"name": "Dev", "form": "7B", "mark": 70},
    {"name": "Gus", "form": "7C", "mark": 90},
    {"name": "Ben", "form": "7A", "mark": 55},
    {"name": "Eve", "form": "7B", "mark": 72},
    {"name": "Hal", "form": "7C", "mark": 66},
    {"name": "Cal", "form": "7A", "mark": 57},
    {"name": "Fay", "form": "7B", "mark": 48},
]

marks = [student["mark"] for student in students]
mark, name = max([(student["mark"], student["name"]) for student in students])
average = sum(marks) / len(marks)
print(f"All: {len(marks)} students, average {average:.1f}, top {name} ({mark})")

forms = {}
for student in students:
    form = student["form"]
    if form not in forms:
        forms[form] = []
    forms[form].append(student)

for form in sorted(forms):
    group = forms[form]
    marks = [student["mark"] for student in group]
    mark, name = max([(student["mark"], student["name"]) for student in group])
    average = sum(marks) / len(marks)
    print(f"{form}: {len(group)} students, average {average:.1f}, top {name} ({mark})")
