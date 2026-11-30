def test_lists_the_text_files(run):
    run("ex01_list_notes").should_print(
        "groceries.txt", "holiday.txt", "todo.txt", "3 text files"
    )


def test_finds_a_new_file(run):
    result = run("ex01_list_notes", files={"notes/birthdays.txt": "Ada: 10 December\n"})
    result.should_print(
        "birthdays.txt", "groceries.txt", "holiday.txt", "todo.txt", "4 text files"
    )
