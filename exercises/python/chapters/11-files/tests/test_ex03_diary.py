def test_adds_the_entry_and_prints_the_diary(run):
    run("ex03_diary", typed="Rained all day\n").should_print(
        "Entry: Rained all day",
        "1. Bought a plant",
        "2. Went swimming",
        "3. Rained all day",
    )


def test_keeps_the_old_entries_in_the_file(run):
    result = run("ex03_diary", typed="Rained all day\n")
    if result.error:
        raise AssertionError(f"your program stopped with an error: {result.error}")
    saved = (result.folder / "diary.txt").read_text(encoding="utf-8")
    wanted = "Bought a plant\nWent swimming\nRained all day\n"
    if saved != wanted:
        raise AssertionError(
            f"diary.txt should hold\n{wanted}\nbut it holds\n{saved}"
        )


def test_starts_a_new_diary(run, workdir):
    (workdir / "diary.txt").unlink()
    run("ex03_diary", typed="First day\n").should_print("Entry: First day", "1. First day")
