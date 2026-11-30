def test_prints_the_table(run):
    run("ex06_price_table").should_print(
        "Tea         2.40",
        "Cake        3.15",
        "Sandwich    5.50",
        "Total      11.05",
    )
