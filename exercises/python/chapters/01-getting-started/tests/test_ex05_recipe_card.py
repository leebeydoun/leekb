def test_prints_the_card(run):
    run("ex05_recipe_card").should_print(
        "Pancakes",
        "",
        "You need:",
        "- 2 eggs",
        "- 100 g flour",
        "- 300 ml milk",
        "",
        "Whisk everything together, then fry in a hot pan.",
    )
