"""Problem references written as [Title (number)](../lesson-page.md) must name a real problem from data/problems.yaml,
with its exact title, and point to a lesson page where that problem appears."""
import re
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
from problems import lesson_pages  # noqa: E402

REF = re.compile(r"\[([^\]]+?) \((\d+)\)\]\(\.\./([^)#]+)\)")


def test_problem_references_match_the_problem_list():
    problems = yaml.safe_load((ROOT / "data" / "problems.yaml").read_text(encoding="utf-8"))
    pages = lesson_pages()
    where: dict[int, set[str]] = {}
    titles: dict[int, str] = {}
    for p in problems:
        titles[p["id"]] = p["title"]
        where.setdefault(p["id"], set()).add(pages[str(p["lesson"])][0])
    found = 0
    for f in sorted((ROOT / "docs").glob("*/*.md")):
        for title, num, page in REF.findall(f.read_text(encoding="utf-8")):
            found += 1
            pid = int(num)
            assert pid in titles, f"{f.name}: {pid} is not in problems.yaml"
            assert title == titles[pid], f"{f.name}: {pid} is titled {titles[pid]!r}, not {title!r}"
            assert page in where[pid], f"{f.name}: {pid} links to {page}, which doesn't list it"
    assert found > 200
