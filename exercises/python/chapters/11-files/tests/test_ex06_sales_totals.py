def saved_totals(result):
    path = result.folder / "totals.csv"
    if not path.exists():
        raise AssertionError("your program should create totals.csv, but it doesn't")
    return path.read_text(encoding="utf-8").splitlines()


def check_totals(result, wanted):
    saved = saved_totals(result)
    if saved != wanted:
        shown = "\n".join(f"    {line}" for line in wanted)
        got = "\n".join(f"    {line}" for line in saved) or "    (nothing)"
        raise AssertionError(f"totals.csv should hold\n{shown}\nbut it holds\n{got}")


def test_writes_the_totals(run):
    result = run("ex06_sales_totals")
    result.should_print("Wrote 3 items to totals.csv")
    check_totals(result, ["item,total", "cake,6.00", "scone,2.25", "tea,7.50"])


def test_reads_whatever_the_file_holds(run):
    sales = "day,item,amount\nFri,soup,4.25\nFri,bread,1.10\nSat,soup,4.25\n"
    result = run("ex06_sales_totals", files={"sales.csv": sales})
    result.should_print("Wrote 2 items to totals.csv")
    check_totals(result, ["item,total", "bread,1.10", "soup,8.50"])
