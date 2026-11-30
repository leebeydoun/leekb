def test_prints_the_path(run):
    run("ex07_fix_path").should_print(r"C:\new\tasks.txt")
