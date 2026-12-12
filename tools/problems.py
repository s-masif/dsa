"""Problem database tools.

    python tools/problems.py verify   # check every problem against the reference index (needs network)
    python tools/problems.py check    # offline: schema + recorded verification must match the data
    python tools/problems.py generate # write generated/practice-*.md and generated/problem-index.md

Verification source: the doocs/leetcode repository, whose per-problem README_EN.md files record the official
LeetCode number, title, URL slug and difficulty. Where NeetCode's public site data lists the same problem, its
number and difficulty are compared too. Results are stored in data/problem_checks.json so CI can run offline.
"""
from __future__ import annotations

import datetime as dt
import json
import re
import subprocess
import sys
import urllib.parse
import urllib.request
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "problems.yaml"
CHECKS = ROOT / "data" / "problem_checks.json"
GEN = ROOT / "generated"
DIFFICULTIES = {"Easy", "Medium", "Hard"}
LISTS = ROOT / "data" / "public_lists.json"
RUNGS = ["foundation", "practice", "variation", "combine", "stretch", "interview"]
REQUIRED = ["id", "slug", "title", "difficulty", "lesson", "rung", "summary", "teaches"]
RAW = "https://raw.githubusercontent.com/doocs/leetcode/main/"


def load() -> list[dict]:
    return yaml.safe_load(DATA.read_text(encoding="utf-8"))


def schema_errors(problems: list[dict]) -> list[str]:
    errs, seen = [], set()
    for p in problems:
        tag = f"{p.get('id')} {p.get('slug')}"
        for k in REQUIRED:
            if k not in p or p[k] in (None, ""):
                errs.append(f"{tag}: missing {k}")
        if p.get("difficulty") not in DIFFICULTIES:
            errs.append(f"{tag}: bad difficulty")
        if p.get("rung") not in RUNGS:
            errs.append(f"{tag}: bad rung {p.get('rung')}")
        if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", str(p.get("slug", ""))):
            errs.append(f"{tag}: bad slug")
        key = (p.get("slug"), p.get("lesson"))
        if key in seen:
            errs.append(f"{tag}: listed twice in lesson {p.get('lesson')}")
        seen.add(key)
    by_slug: dict[str, dict] = {}
    for p in problems:  # the same problem may appear in several lessons, but must agree everywhere
        q = by_slug.setdefault(p["slug"], p)
        for k in ("id", "title", "difficulty"):
            if q.get(k) != p.get(k):
                errs.append(f"{p['slug']}: {k} differs between lessons")
    return errs


def url(p: dict) -> str:
    return f"https://leetcode.com/problems/{p['slug']}/"


def _doocs_dirs() -> dict[int, str]:
    cache = ROOT / ".cache" / "doocs_dirs.txt"
    if not cache.exists():
        raise SystemExit("Run tools/fetch_index.sh first (lists the reference index folders).")
    out = {}
    for line in cache.read_text(encoding="utf-8").splitlines():
        m = re.match(r"solution/\d{4}-\d{4}/(\d{4})\.([^/]+)$", line)
        if m:
            out[int(m.group(1))] = line
    return out


def _fetch(path: str, full: bool = False) -> str:
    cache = ROOT / ".cache" / ("readme_full" if full else "readme") / (path.replace("/", "_") + ".md")
    if cache.exists():
        return cache.read_text(encoding="utf-8")
    with urllib.request.urlopen(RAW + urllib.parse.quote(path), timeout=30) as r:
        text = (r.read() if full else r.read(4000)).decode("utf-8", "replace")
    cache.parent.mkdir(parents=True, exist_ok=True)
    cache.write_text(text, encoding="utf-8")
    return text


def verify() -> int:
    problems = load()
    errs = schema_errors(problems)
    dirs = _doocs_dirs()
    nc_path = ROOT / ".cache" / "neetcode.json"
    neet = {}
    if nc_path.exists():
        for e in json.loads(nc_path.read_text(encoding="utf-8")):
            neet[e["link"].strip("/")] = (int(e["code"].split("-")[0]), e["difficulty"])
    checks = {}
    for p in {p["slug"]: p for p in problems}.values():
        tag = f"{p['id']} {p['slug']}"
        d = dirs.get(p["id"])
        if not d:
            errs.append(f"{tag}: number not found in reference index")
            continue
        try:
            head = _fetch(d + "/README_EN.md")
        except OSError as e:
            errs.append(f"{tag}: could not fetch reference page {d!r}: {e}")
            continue
        m_title = re.search(r"^# \[(\d+)\. (.+?)\]\(https://leetcode\.com/problems/([^/)]+)", head, re.M)
        m_diff = re.search(r"^difficulty: (\w+)", head, re.M)
        if not (m_title and m_diff):
            errs.append(f"{tag}: could not read reference header")
            continue
        raw_title = m_title.group(2).strip()
        locked = raw_title.endswith("🔒")  # the reference index marks Premium problems with a lock
        ref = {"id": int(m_title.group(1)), "title": raw_title.removesuffix("🔒").strip(), "slug": m_title.group(3),
               "difficulty": m_diff.group(1), "premium": locked}
        if bool(p.get("premium")) != locked:
            errs.append(f"{tag}: premium flag is {bool(p.get('premium'))}, reference says {locked}")
        if p.get("title_from_leetcode_page") and ref["title"] == p["title"].rstrip("?"):
            ref["title"] = p["title"]  # the reference drops a trailing "?"; title confirmed on leetcode.com
        for k in ("id", "title", "slug", "difficulty"):
            if ref[k] != p[k]:
                errs.append(f"{tag}: {k} is {p[k]!r}, reference says {ref[k]!r}")
        if p["slug"] in neet:
            nid, ndiff = neet[p["slug"]]
            if nid != p["id"] or ndiff != p["difficulty"]:
                errs.append(f"{tag}: NeetCode data disagrees ({nid}, {ndiff})")
        checks[p["slug"]] = {**ref, "neetcode_agrees": p["slug"] in neet, "checked": dt.date.today().isoformat()}
    if errs:
        print("\n".join(errs))
        return 1
    CHECKS.write_text(json.dumps(checks, indent=1, sort_keys=True) + "\n", encoding="utf-8")
    # Which of our problems are on the public Blind 75 / NeetCode 150 lists (NeetCode's own site data).
    lists = {}
    if nc_path.exists():
        for e in json.loads(nc_path.read_text(encoding="utf-8")):
            slug = e["link"].strip("/")
            tags = [name for key, name in (("blind75", "Blind 75"), ("neetcode150", "NeetCode 150")) if e.get(key)]
            if tags and slug in checks:
                lists[slug] = tags
        LISTS.write_text(json.dumps(lists, indent=1, sort_keys=True) + "\n", encoding="utf-8")
    print(f"verified {len(checks)} problems ({len(lists)} on Blind 75 / NeetCode 150)")
    return 0


def check() -> int:
    problems = load()
    errs = schema_errors(problems)
    checks = json.loads(CHECKS.read_text(encoding="utf-8")) if CHECKS.exists() else {}
    for p in problems:
        c = checks.get(p["slug"])
        if not c:
            errs.append(f"{p['slug']}: not verified yet (run verify)")
        elif any(c[k] != p[k] for k in ("id", "title", "difficulty")):
            errs.append(f"{p['slug']}: data changed since verification")
    if errs:
        print("\n".join(errs))
        return 1
    print(f"ok: {len(problems)} entries, {len(checks)} verified problems")
    return 0


def lesson_pages() -> dict[str, tuple[str, str]]:
    """Lesson number -> (page path inside docs/, lesson title), read from each page's first heading."""
    out = {}
    for f in sorted((ROOT / "docs").glob("*/*.md")):
        first = f.read_text(encoding="utf-8").split("\n", 1)[0]
        m = re.match(r"# (\d+\.\d+) (.+)", first)
        r = re.match(r"# Part ([IVX]+) review", first)
        if m:
            out[m.group(1)] = (f.relative_to(ROOT / "docs").as_posix(), m.group(2))
        elif r:
            out[f"{r.group(1)}.R"] = (f.relative_to(ROOT / "docs").as_posix(), f"Part {r.group(1)} review")
    return out


def pattern_drill(problems: list[dict], pages: dict) -> str:
    """A mixed list of problems to name the pattern for, built only from problems.yaml (fixed order, no randomness)."""
    import random
    pool = [p for p in problems if not str(p["lesson"]).endswith(".R") and not p.get("premium")
            and p["rung"] in ("practice", "variation", "combine", "interview")]
    rng = random.Random(37)                     # fixed seed: the drill is the same on every build
    rng.shuffle(pool)
    rounds = [pool[i:i + 10] for i in range(0, min(len(pool), 60), 10)]
    out = []
    for r, chunk in enumerate(rounds, 1):
        out += [f"### Round {r}", ""]
        for n, p in enumerate(chunk, 1):
            path, title = pages[str(p["lesson"])]
            out.append(f"{n}. **{p['title']}** ({p['id']}) · {p['difficulty']}  ")
            out.append(f"    *What it asks:* {p['summary']}")
            out.append("")
            out.append('    ??? note "Which pattern?"')
            out.append(f"        Lesson [{p['lesson']} {title}](../{path}): {p['teaches']}")
            out.append("")
    return "\n".join(out)


def worked_ids() -> dict[str, set[int]]:
    """Lesson -> problem numbers solved in full in that lesson (src/dsa/worked/lXX_Y.py, @lc(NNN ...))."""
    out: dict[str, set[int]] = {}
    for f in (ROOT / "src" / "dsa" / "worked").glob("l*_*.py"):
        unit, part = f.stem[1:].split("_")
        out[f"{int(unit)}.{int(part)}"] = {int(x) for x in re.findall(r"^@?lc\((\d+)", f.read_text(), re.M)}
    return out


def generate() -> int:
    problems = load()
    worked = worked_ids()
    public = json.loads(LISTS.read_text(encoding="utf-8")) if LISTS.exists() else {}
    GEN.mkdir(exist_ok=True)
    by_lesson: dict[str, list[dict]] = {}
    for p in problems:
        by_lesson.setdefault(str(p["lesson"]), []).append(p)
    for lesson, items in by_lesson.items():
        items.sort(key=lambda p: (RUNGS.index(p["rung"]), p.get("order", 0)))
        lines = []
        for n, p in enumerate(items, 1):
            lock = " (LeetCode Premium)" if p.get("premium") else ""
            done = " · *solved in full above*" if p["id"] in worked.get(lesson, ()) else ""
            tags = "".join(f" · `{t}`" for t in public.get(p["slug"], []))
            lines.append(f"{n}. **[{p['id']}. {p['title']}]({url(p)})** · {p['difficulty']}{lock}{tags}{done}  ")
            if lesson.endswith(".R"):  # review: the technique stays hidden until the reader asks
                lines.append(f"    *What it asks:* {p['summary']}")
                lines.append("")
                lines.append('    ??? note "Hint: which idea?"')
                lines.append(f"        {p['teaches']}")
            else:
                lines.append(f"    *What it asks:* {p['summary']}  ")
                lines.append(f"    *What it teaches:* {p['teaches']}")
            lines.append("")
        (GEN / f"practice-{lesson}.md").write_text("\n".join(lines), encoding="utf-8")
    # index of all problems, ordered by lesson
    rows = ["| # | Problem | Level | Lesson | Step | Lists |", "| --- | --- | --- | --- | --- | --- |"]
    review_after = {"II": 13, "III": 16, "IV": 20, "V": 25, "VI": 29}  # a part's review follows its last unit

    def lesson_key(s: str):
        if s.endswith(".R"):
            return (review_after[s[:-2]], 999)
        unit, lesson = s.split(".")
        return (int(unit), int(lesson))
    for p in sorted(problems, key=lambda p: (lesson_key(str(p["lesson"])), RUNGS.index(p["rung"]))):
        tags = ", ".join(public.get(p["slug"], []))
        rows.append(f"| {p['id']} | [{p['title']}]({url(p)}) | {p['difficulty']} | {p['lesson']} | {p['rung']} | {tags} |")
    (GEN / "problem-index.md").write_text("\n".join(rows) + "\n", encoding="utf-8")
    (GEN / "pattern-drill.md").write_text(pattern_drill(problems, lesson_pages()) + "\n", encoding="utf-8")
    from memory_pages import generate as generate_memory_pages  # Part X: templates and revision tracker
    generate_memory_pages()
    print(f"generated practice lists for {len(by_lesson)} lessons")
    return 0


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "check"
    sys.exit({"verify": verify, "check": check, "generate": generate}[cmd]())
