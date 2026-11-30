"""Exercise 7: Class report

The list below holds one test's marks, one dictionary per student. Print a report with one line for
the whole year, then one line for each form, with the forms in alphabetical order. Each line gives
the number of students, the average mark to one decimal place, and the student with the top mark:

    All: 8 students, average 67.4, top Gus (90)
    7A: 3 students, average 64.3, top Ada (81)
    7B: 3 students, average 63.3, top Eve (72)
    7C: 2 students, average 78.0, top Gus (90)

Use a list comprehension for the marks, group the students by form, and find each top student by
comparing (mark, name) tuples.
"""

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

# Write your program below this line.
