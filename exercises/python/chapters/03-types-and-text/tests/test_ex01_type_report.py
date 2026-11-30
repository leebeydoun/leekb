def test_prints_four_types(run):
    run("ex01_type_report").should_print(
        "<class 'int'>",
        "<class 'float'>",
        "<class 'str'>",
        "<class 'bool'>",
    )
