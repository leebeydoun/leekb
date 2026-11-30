def test_prints_the_top_three(run):
    run("ex06_top_sellers").should_print("1. gloves: 11", "2. hat: 11", "3. scarf: 9")
