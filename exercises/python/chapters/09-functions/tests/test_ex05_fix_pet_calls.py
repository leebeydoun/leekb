def test_prints_three_pets(run):
    run("ex05_fix_pet_calls").should_print(
        "Rex is a 4-year-old dog.",
        "Tibbles is a 2-year-old cat.",
        "Polly is a 30-year-old parrot.",
    )
