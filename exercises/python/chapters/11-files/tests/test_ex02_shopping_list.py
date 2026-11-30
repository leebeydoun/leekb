def test_numbers_the_items(run):
    run("ex02_shopping_list").should_print(
        "1. apples", "2. bread", "3. cheese", "4. dates", "4 items"
    )


def test_reads_whatever_the_file_holds(run):
    result = run("ex02_shopping_list", files={"shopping.txt": "\nrice\n\n\nsoap\n"})
    result.should_print("1. rice", "2. soap", "2 items")
