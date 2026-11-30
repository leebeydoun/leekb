BOOKS = [
    {"title": "Emma", "author": "Jane Austen", "pages": 474, "finished": True, "rating": 3},
    {"title": "Dracula", "author": "Bram Stoker", "pages": 418, "finished": False, "rating": 0},
    {"title": "Hello, Sun", "author": "Sam Okafor", "pages": 96, "finished": True, "rating": 5},
]


def test_export_csv(load, workdir):
    ex = load("ex10_export_csv")
    ex.export_csv(BOOKS, "out.csv")
    path = workdir / "out.csv"
    if not path.exists():
        raise AssertionError("export_csv(books, 'out.csv') should create out.csv, but it didn't")
    expected = [
        "title,author,pages,rating",
        "Emma,Jane Austen,474,3",
        "Dracula,Bram Stoker,418,",
        '"Hello, Sun",Sam Okafor,96,5',
    ]
    got = path.read_text(encoding="utf-8").splitlines()
    if got != expected:
        wanted = "\n".join(f"    {line}" for line in expected)
        lines = "\n".join(f"    {line}" for line in got) or "    (nothing)"
        raise AssertionError(f"out.csv should hold\n{wanted}\nbut it holds\n{lines}")
