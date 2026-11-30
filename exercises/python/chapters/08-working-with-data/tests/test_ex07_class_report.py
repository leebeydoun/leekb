def test_prints_the_report(run):
    run("ex07_class_report").should_print(
        "All: 8 students, average 67.4, top Gus (90)",
        "7A: 3 students, average 64.3, top Ada (81)",
        "7B: 3 students, average 63.3, top Eve (72)",
        "7C: 2 students, average 78.0, top Gus (90)",
    )
