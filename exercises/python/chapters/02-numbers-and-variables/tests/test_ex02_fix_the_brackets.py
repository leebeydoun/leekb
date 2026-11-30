def test_prints_the_right_answers(run):
    run("ex02_fix_the_brackets").should_print("Average: 12.0", "Each pays: 13.0")
