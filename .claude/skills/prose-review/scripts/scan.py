"""Mechanical prose scan for the site's content, against the rules in prose-check.md.

Usage:
    python3 scan.py [paths...]        files or folders; defaults to the content files git sees as changed

Checks only what a script can check reliably. Each finding names its rule code from prose-check.md.
Judgement calls (flow, clarity, accuracy) are left to the fresh-reader review in SKILL.md.

Prints one line per finding:  path:line  CODE  message  | excerpt
Always exits 0: the findings are advice for a reviewer, not a build gate.
"""

import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]

BANNED = ["easy", "simple", "quick", "very", "just", "really", "simply"]
# "obvious" and "surprising" may describe a feeling ("it seems obvious"); flag them as verdicts
JUDGEMENTS = ["surprisingly", "obviously", "it is obvious", "it's obvious", "clearly"]
# textbook tells and stock openers (H3, H6)
TEXTBOOK = [
    r"\bis a name for\b",
    r"\bmathematics (avoids|talks about|uses|needs)\b",
    r"\bthe central skill\b",
    r"\bit is a route through\b",
    r"\bit can be shown\b",
    r"\bthe reader\b",
    r"\bin this guide,? we'?ll\b",
    r"\bin this guide we will\b",
    r"^(imagine|think of|pick|suppose someone)\b",
]
WEASELS = ["often", "many", "generally", "a lot", "usually", "various"]
VAGUE = [r"\bas before\b", r"\b(built|works|done) like this\b", r"\bin this way\b", r"\bthis way\b", r"\b(figure|diagram|example|table|code|shown|see) (above|below)\b", r"\bthe (one|line|picture) above\b"]
LONG_SENTENCE = 25
# capitalised words a sentence-case heading may still contain
PROPER_NOUNS = {"Python", "PowerShell", "Windows", "Linux", "Visual", "Studio", "Code", "Enter", "I"}  # prose-check C2 aims for under 20; flag clear overshoots only


def changed_files() -> list[Path]:
    out = subprocess.run(
        ["git", "status", "--porcelain", "--untracked-files=all", "content", "public/quizzes"],
        cwd=ROOT,
        capture_output=True,
        text=True,
    ).stdout
    paths = [ROOT / line[3:].strip() for line in out.splitlines() if line.strip()]
    return [p for p in paths if p.suffix in {".mdx", ".md", ".json"} and p.exists()]


def expand(args: list[str]) -> list[Path]:
    paths: list[Path] = []
    for arg in args:
        p = Path(arg)
        p = p if p.is_absolute() else Path.cwd() / p
        if p.is_dir():
            paths += sorted(q for q in p.rglob("*") if q.suffix in {".mdx", ".md"})
        elif p.exists():
            paths.append(p)
    return paths


def prose_lines(text: str) -> list[tuple[int, str]]:
    """The lines a reader reads as prose, with code, maths, directives and frontmatter blanked out."""
    lines = text.splitlines()
    result = []
    in_fence = False
    in_front = lines[:1] == ["---"]
    for number, line in enumerate(lines, 1):
        stripped = line.strip()
        if in_front:
            if number > 1 and stripped == "---":
                in_front = False
            continue
        if stripped.startswith("```"):
            in_fence = not in_fence
            continue
        if in_fence or stripped.startswith(("::", "{/*", "import ", "<")):
            continue
        if re.fullmatch(r"\|?[\s:|-]+\|?", stripped):  # table separator row
            continue
        clean = re.sub(r"`[^`]*`", "CODE", line)
        clean = re.sub(r"\$\$.*?\$\$", "EXPR", clean)
        clean = re.sub(r":ref(\[[^\]]*\])?\{#[^}]*\}", "REF", clean)
        clean = re.sub(r"\[[^\]]*\]\([^)]*\)", "LINK", clean)  # link text is usually a page title
        result.append((number, clean))
    return result


def quiz_lines(text: str) -> list[tuple[int, str]]:
    """Each piece of reader-facing text in a quiz file, with the line it starts on."""
    data = json.loads(text)
    raw = text.splitlines()
    result = []
    for q in data.get("questions", []):
        for value in [q.get("question", ""), q.get("explanation", ""), *q.get("options", [])]:
            needle = json.dumps(value)[1:40]
            number = next((i for i, line in enumerate(raw, 1) if needle in line), 0)
            clean = re.sub(r"`[^`]*`", "CODE", value)
            clean = re.sub(r"\$\$.*?\$\$", "EXPR", clean)
            clean = re.sub(r":ref(\[[^\]]*\])?\{#[^}]*\}", "REF", clean)
            result.append((number, clean))
    return result


def python_quizzes() -> set[str]:
    """Quiz names used by Python pages, so their text gets the Python rules too."""
    names = set()
    for page in (ROOT / "content" / "python").rglob("*.mdx"):
        names |= set(re.findall(r'::quiz\{src="([^"]+)"', page.read_text(encoding="utf-8")))
    return names


def words(pattern_words: list[str]) -> re.Pattern:
    return re.compile(r"\b(" + "|".join(re.escape(w) for w in pattern_words) + r")\b", re.I)


BANNED_RE = words(BANNED)
JUDGEMENT_RE = words(JUDGEMENTS)
WEASEL_RE = words(WEASELS)
VAGUE_RE = re.compile("|".join(VAGUE), re.I)
TEXTBOOK_RE = re.compile("|".join(TEXTBOOK), re.I)
# common British spellings (V9); "-ise" verbs are matched by stem so "promise", "exercise" stay
BRITISH_RE = re.compile(
    r"\bmaths\b|\b(memor|recogn|organ|summar|real|minim|maxim|emphas|categor|standard|general|"
    r"visual|special|character|apolog|critic|prior|util|normal|factor)is(e|es|ed|ing|ation)\b|"
    r"\b(colou?r(?=ed|s|ing)|colour|behaviour|favourite|neighbour|centre|centred|metre|litre|"
    r"programme|practise|practised|practising|analyse|analysed|modelling|labelled|travelled|"
    r"towards|whilst|amongst|grey)\b",
    re.I,
)
HEDGES_RE = re.compile(r"\b(I think|I believe|I feel|in my opinion|arguably|perhaps|probably)\b", re.I)


def scan(path: Path) -> list[str]:
    text = path.read_text(encoding="utf-8")
    rel = path.relative_to(ROOT) if path.is_relative_to(ROOT) else path
    lines = quiz_lines(text) if path.suffix == ".json" else prose_lines(text)
    is_python = "content/python" in str(rel) or path.stem in python_quizzes()
    is_quiz = path.suffix == ".json"
    findings = []

    def add(number: int, code: str, message: str, line: str) -> None:
        excerpt = line.strip()
        excerpt = excerpt if len(excerpt) <= 90 else excerpt[:87] + "..."
        findings.append(f"{rel}:{number}  {code}  {message}  | {excerpt}")

    for number, line in lines:
        for m in BANNED_RE.finditer(line):
            add(number, "V3", f'"{m.group(0)}": fine meaning "only" or in its plain sense, not to play down effort', line)
        for m in BRITISH_RE.finditer(line):
            add(number, "V9", f'British spelling "{m.group(0)}": use American English', line)
        for m in JUDGEMENT_RE.finditer(line):
            add(number, "V3", f'judgement word "{m.group(0)}"', line)
        if "—" in line or re.search(r"\s–\s|\s-\s|\s--\s", line):
            add(number, "V4", "dash used as punctuation", line)
        for m in re.finditer(r"\bonly if\b", line, re.I):
            if not re.search(r"\bif and only if\b", line, re.I):
                add(number, "V5", '"only if" on its own: say "exactly when"', line)
        for m in WEASEL_RE.finditer(line):
            # "how many", "as many as" and "that many" ask for or state an exact count
            if m.group(0).lower() == "many" and re.search(r"\b(how|as|that|however|too|so)\s+$", line[: m.start()], re.I):
                continue
            add(number, "C7", f'weasel word "{m.group(0)}": make the claim specific', line)
        for m in VAGUE_RE.finditer(line):
            add(number, "F8", f'vague pointer "{m.group(0)}": name the thing', line)
        # a colon or semicolon joining two parts of a sentence; colons that end a line introduce
        # a list, and "**Term:**" or "[Link](...):" at the start of a list item are fine
        body = re.sub(r"^\s*(\d+\.|[-*])\s+(\*\*[^*]+\*\*|\[[^\]]+\]\([^)]*\)|LINK|CODE)\s*:?", "", line)
        body = re.sub(r"https?://\S+|:\w+(\[[^\]]*\])?\{[^}]*\}|\d:\d", "", body)
        if re.search(r";\s|:\s+\S", body) and not line.lstrip().startswith("|"):
            add(number, "V8", "colon or semicolon inside a sentence: split it into two sentences", line)
        for m in HEDGES_RE.finditer(line):
            add(number, "H7", f'hedge "{m.group(0)}": state the claim plainly, or fix it', line)
        for m in TEXTBOOK_RE.finditer(line.strip()):
            add(number, "H6", f'textbook tell or stock opener "{m.group(0)}": say it in your own voice', line)
        if is_python and re.search(r"\bimagine\b", line, re.I):
            add(number, "S2", 'Python guides open with the point, not "Imagine..."', line)
        # quiz and exercise questions are real questions; only flag ones in running prose
        if not is_quiz and re.search(r"\?\s*$", line) and not line.lstrip().startswith(("|", "-", "1", "*")):
            add(number, "V2", "question: fine if the reader would really ask it and it is answered next", line)
        heading = re.match(r"#{2,6}\s+(.*)", line)
        if heading:
            caps = [
                w
                for w in heading.group(1).split()[1:]
                if re.match(r"[A-Z][a-z]", w) and w.strip(",.:") not in PROPER_NOUNS
            ]
            if caps:
                add(number, "S4", f"heading may not be sentence case ({', '.join(caps)})", line)

    if path.suffix != ".json":
        findings += paragraph_checks(lines, add)
    return findings


def paragraph_checks(lines, add) -> list[str]:
    """Sentence length (C2) and paragraph length (S1), over paragraphs joined from wrapped lines."""
    paragraphs: list[tuple[int, str]] = []
    start, buffer = 0, []
    previous = None
    for number, line in lines + [(10**9, "")]:
        stripped = line.strip()
        is_prose = stripped and not stripped.startswith(("#", "|", "-", "*", ">")) and not re.match(r"\d+\.", stripped)
        contiguous = previous is not None and number == previous + 1
        if is_prose and (contiguous or not buffer):
            if not buffer:
                start = number
            buffer.append(stripped)
        else:
            if buffer:
                paragraphs.append((start, " ".join(buffer)))
            buffer = [stripped] if is_prose else []
            start = number
        previous = number

    for start, paragraph in paragraphs:
        sentences = [s for s in re.split(r"(?<=[.!?])\s+(?=[A-Z`\"'(])", paragraph) if s.strip()]
        if len(sentences) > 4:
            add(start, "S1", f"paragraph has {len(sentences)} sentences (aim for 2 to 4)", paragraph)
        for sentence in sentences:
            count = len(sentence.split())
            if count > LONG_SENTENCE:
                add(start, "C2", f"sentence of {count} words", sentence)
    return []


def main() -> None:
    paths = expand(sys.argv[1:]) if sys.argv[1:] else changed_files()
    if not paths:
        print("No content files to scan (none given, and git shows no changed content).")
        return
    total = 0
    for path in paths:
        # sort by line number: the paragraph checks are added after the line checks
        findings = sorted(scan(path), key=lambda f: int(f.split("  ")[0].rsplit(":", 1)[1]))
        total += len(findings)
        for finding in findings:
            print(finding)
    print(f"\n{total} findings in {len(paths)} files. Each is a prompt to look, not a verdict.")


if __name__ == "__main__":
    main()
