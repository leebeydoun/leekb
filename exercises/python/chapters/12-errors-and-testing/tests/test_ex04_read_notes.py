def test_prints_each_note_with_a_dash(run):
    run("ex04_read_notes", files={"notes.txt": "buy milk\ncall Sam\n"}).should_print(
        "- buy milk", "- call Sam"
    )


def test_explains_a_missing_file(run):
    run("ex04_read_notes").should_print("No notes yet.")
