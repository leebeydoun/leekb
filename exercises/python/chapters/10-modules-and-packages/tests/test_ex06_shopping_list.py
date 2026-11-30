def test_prints_the_list(run):
    run("ex06_shopping_list").should_print(
        "Shopping list", "[ ] pasta", "[ ] oats", "[ ] flour"
    )
