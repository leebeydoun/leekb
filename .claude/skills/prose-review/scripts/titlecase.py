"""Title case for the site's names and headings (prose-check S4).
Capitalize every word except articles, coordinating conjunctions and prepositions of four letters
or fewer, unless first or last, or right after a colon. Code, maths and set terms keep their case."""
import re, json, os, sys, glob
MINOR = set("a an the and but or nor for so yet as at by for from in into of off on onto out over per to up via with than".split())
# words whose case is fixed whatever their position
KEEP = {"e": "e", "pytest": "pytest", "uv": "uv", "f-strings": "f-strings", "f-string": "f-string", "i": "i", "csv": "CSV", "json": "JSON"}
TOKEN = re.compile(r"(`[^`]*`|\$\$.*?\$\$|\[[^\]]*\]\([^)]*\)|[A-Za-z][\w'’.-]*|[^\sA-Za-z`$\[]+|\s+)")
# particles of phrasal verbs ("Lining Up", "Come Out") are capitalized wherever they fall
PARTICLES = {"up", "out", "down", "off", "back"}
def cap(word):
    if word.lower() in KEEP: return KEEP[word.lower()]
    if any(c.isupper() for c in word[1:]): return word  # already mixed case (e.g. McDonald)
    parts = word.split("-")
    # in a hyphenated word, minor words after the first part stay lowercase ("Yes-or-No")
    return "-".join(
        p if (i and p.lower() in MINOR) else (p[:1].upper() + p[1:])
        for i, p in enumerate(parts)
    )
def title_case(text):
    tokens = TOKEN.findall(text)
    words = [i for i, t in enumerate(tokens) if re.match(r"[A-Za-z]", t)]
    # the last word only counts as last when nothing but punctuation follows it
    last = max((i for i, t in enumerate(tokens) if not t.isspace() and not re.fullmatch(r"[.,:;!?)\]]+", t)), default=None)
    out = list(tokens); after_colon = False
    first_any = next((i for i, t in enumerate(tokens) if not t.isspace()), None)
    for i, t in enumerate(tokens):
        if t.isspace(): continue
        if not re.match(r"[A-Za-z]", t):
            if ":" in t: after_colon = True
            continue
        low = t.lower()
        prev = next((tokens[j] for j in range(i - 1, -1, -1) if not tokens[j].isspace()), "")
        nxt = next((tokens[j] for j in range(i + 1, len(tokens)) if not tokens[j].isspace()), "")
        is_math = (
            (len(t) == 1 and low != "a")  # a single-letter variable: x, n, e, i
            or any(ord(c) > 127 for c in t)  # x², xⁿ, b√2
            or re.search(r"[=+−×/<>≤≥^]", prev + nxt)  # next to an operator: xy = c
        )
        if is_math: out[i] = t
        elif low in KEEP: out[i] = KEEP[low]
        elif i == first_any or i == last or after_colon: out[i] = cap(t)
        elif low in PARTICLES: out[i] = cap(t)
        elif low in MINOR: out[i] = low
        else: out[i] = cap(t)
        after_colon = False
    return "".join(out)
if __name__ == "__main__":
    for t in sys.argv[1:]: print(f"{t!r} -> {title_case(t)!r}")
