"""Exercise 13: Gradebook (solution)"""

students = [
    {"name": "Ada", "scores": [78, 84, 81]},
    {"name": "Ben", "scores": [70, 59, 73]},
    {"name": "Cleo", "scores": [92, 85]},
]

top_name = ""
top_average = 0
for student in students:
    name = student["name"]
    scores = student["scores"]
    average = sum(scores) / len(scores)
    print(f"{name}: {round(average, 1)}")
    if average > top_average:
        top_name = name
        top_average = average

print(f"Top student: {top_name}")
