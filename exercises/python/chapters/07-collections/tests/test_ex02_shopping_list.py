def test_three_items(run):
    run("ex02_shopping_list", typed="milk\neggs\nbread\n\n").should_print(
        "Item: milk",
        "Item: eggs",
        "Item: bread",
        "Item: ",
        "3 items:",
        "- milk",
        "- eggs",
        "- bread",
    )


def test_no_items(run):
    run("ex02_shopping_list", typed="\n").should_print("Item: ", "0 items:")
