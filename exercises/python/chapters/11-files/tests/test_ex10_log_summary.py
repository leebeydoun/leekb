def check_summary(result, wanted):
    path = result.folder / "summary.csv"
    if not path.exists():
        raise AssertionError("your program should create summary.csv, but it doesn't")
    saved = path.read_text(encoding="utf-8").splitlines()
    if saved != wanted:
        shown = "\n".join(f"    {line}" for line in wanted)
        got = "\n".join(f"    {line}" for line in saved) or "    (nothing)"
        raise AssertionError(f"summary.csv should hold\n{shown}\nbut it holds\n{got}")


def test_counts_each_log(run):
    result = run("ex10_log_summary")
    result.should_print("mon.txt: 3", "tue.txt: 2", "wed.txt: 1", "Total: 6")
    check_summary(result, ["file,lines", "mon.txt,3", "tue.txt,2", "wed.txt,1"])


def test_finds_a_new_log(run):
    result = run("ex10_log_summary", files={"logs/fri.txt": "a\n\nb\nc\nd\n"})
    result.should_print(
        "fri.txt: 4",
        "mon.txt: 3",
        "tue.txt: 2",
        "wed.txt: 1",
        "Total: 10",
    )
    check_summary(result, ["file,lines", "fri.txt,4", "mon.txt,3", "tue.txt,2", "wed.txt,1"])
