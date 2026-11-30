def test_prints_both_lines(run):
    run("ex06_prompt_to_file").should_print("Bus 42", "Leaves from stop B")
