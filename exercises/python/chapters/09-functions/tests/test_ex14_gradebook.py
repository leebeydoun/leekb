def test_average(load, expect):
    ex = load("ex14_gradebook")
    expect(ex.average([78, 85]), 81.5, "average([78, 85])")
    expect(ex.average([91, 84, 90]), 88.3, "average([91, 84, 90])")
    expect(ex.average([50]), 50, "average([50])")
    expect(ex.average([]), 0, "average([])")


def test_best_student(load, expect):
    ex = load("ex14_gradebook")
    students = [
        {"name": "Zoe", "marks": [70]},
        {"name": "Yan", "marks": [90, 80]},
        {"name": "Xia", "marks": [85]},
    ]
    expect(ex.best_student(students), "Yan", "best_student with averages 70, 85 and 85")
    level = [{"name": "Kim", "marks": [60]}, {"name": "Lee", "marks": [60]}]
    expect(ex.best_student(level), "Kim", "best_student with two students level on 60")


def test_report(load, expect):
    ex = load("ex14_gradebook")
    students = [{"name": "Sam", "marks": [40, 50]}, {"name": "Tia", "marks": []}]
    expect(ex.report(students), ["Sam: 45.0", "Tia: 0"], "report for Sam [40, 50] and Tia []")


def test_program_output(run):
    run("ex14_gradebook").should_print("Ada: 81.5", "Ben: 64.0", "Cara: 88.3", "New: 0", "Best: Cara")
