def test_prints_the_plan(run):
    run("ex14_seating_plan").should_print(
        "Row 1: Ada - Ben", "Row 2: - - Cleo", "Row 3: Dev Eve -", "Empty seats: 4"
    )
