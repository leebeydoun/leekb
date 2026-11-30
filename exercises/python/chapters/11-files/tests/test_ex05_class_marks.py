def test_prints_the_marks_and_summary(run):
    run("ex05_class_marks").should_print(
        "Ada: 82",
        "Grace: 95",
        "Alan: 71",
        "Katherine: 88",
        "Highest: Grace with 95",
        "Average: 84.0",
    )


def test_reads_whatever_the_file_holds(run):
    result = run("ex05_class_marks", files={"marks.csv": "name,mark\nSam,40\nLee,65\nKim,50\n"})
    result.should_print(
        "Sam: 40", "Lee: 65", "Kim: 50", "Highest: Lee with 65", "Average: 51.7"
    )
