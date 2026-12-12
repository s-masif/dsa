"""Build the generated parts of Part X (Remember it) from data/templates.yaml and data/problems.yaml.

    generated/templates-list.md   the templates to recite (lesson 38.2), included by docs/memory/templates.md
    generated/revision-data.md    the problem and template list for the revision tracker (lesson 38.3)

Called by `python tools/problems.py generate`, so CI builds it with everything else.
"""
from __future__ import annotations

import json
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
GEN = ROOT / "generated"


def load_templates() -> list[dict]:
    return yaml.safe_load((ROOT / "data" / "templates.yaml").read_text(encoding="utf-8"))


def load_problems() -> list[dict]:
    return yaml.safe_load((ROOT / "data" / "problems.yaml").read_text(encoding="utf-8"))


def _problem_by_id() -> dict[int, dict]:
    out = {}
    for p in load_problems():
        out.setdefault(p["id"], p)  # first lesson that lists the problem
    return out


def render_templates() -> str:
    problems = _problem_by_id()
    lines = []
    for tier, heading in (("core", "Core templates"), ("advanced", "Advanced templates")):
        lines += [f"## {heading}", ""]
        number = 0
        for t in load_templates():
            if t["tier"] != tier:
                continue
            number += 1
            p = problems[t["problem"]]
            lines += [
                f"### {t['name']} {{#{t['id']}}}",
                "",
                f"*Lesson [{t['lesson']}](../{t['page']}) · practise on "
                f"[{p['title']} ({p['id']})](https://leetcode.com/problems/{p['slug']}/)*",
                "",
                f"**Memory cue.** {t['cue']}",
                "",
                f"**The trap.** {t['trap']}",
                "",
                '??? success "Reveal the template (write it from memory first)"',
                "",
                "    ```python",
                f'    --8<-- "{t["snippet"]}"',
                "    ```",
                "",
                "    **Checked against:** " + "; ".join(t["read"]) + ". Its behaviour is also compared with an "
                "independent reference in `tests/test_templates.py`.",
                "",
            ]
    return "\n".join(lines)


def render_revision_data() -> str:
    problems = _problem_by_id()
    data = {
        "problems": [
            {"id": p["id"], "title": p["title"], "url": f"https://leetcode.com/problems/{p['slug']}/",
             "lesson": str(p["lesson"])}
            for p in sorted(problems.values(), key=lambda p: p["id"])
        ],
        "templates": [
            {"id": t["id"], "name": t["name"], "tier": t["tier"], "lesson": t["lesson"]}
            for t in load_templates()
        ],
    }
    payload = json.dumps(data, ensure_ascii=False, separators=(",", ":")).replace("<", "\\u003c")
    return f'<script type="application/json" id="revision-data">{payload}</script>\n'


def generate() -> None:
    GEN.mkdir(exist_ok=True)
    (GEN / "templates-list.md").write_text(render_templates(), encoding="utf-8")
    (GEN / "revision-data.md").write_text(render_revision_data(), encoding="utf-8")


if __name__ == "__main__":
    generate()
    print("generated templates list and revision data")
