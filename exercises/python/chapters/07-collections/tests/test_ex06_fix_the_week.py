def test_prints_the_week(run):
    run("ex06_fix_the_week").should_print(
        "First day: Mon", "Last day: Sun", "Weekend: ['Sat', 'Sun']"
    )
