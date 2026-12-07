"""Download the worked examples from each problem statement and store them in data/official_examples.json.

    bash tools/fetch_index.sh            # once: lists the reference index folders
    python tools/official_examples.py    # needs network; writes data/official_examples.json

The examples come from the problem pages mirrored in doocs/leetcode (the same inputs and outputs LeetCode shows).
tests/test_official_examples.py then runs our solutions on them, offline.
"""
import html
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
from problems import _doocs_dirs, _fetch  # noqa: E402

IDS = [1, 3, 11, 15, 20, 26, 28, 33, 39, 46, 47, 52, 53, 56, 57, 62, 63, 70, 72, 76, 77, 78, 79, 84, 90, 91, 121,
       125, 128, 139, 150, 152, 153, 191, 198, 200, 204, 207, 209, 215, 217, 238, 239, 242, 268, 283, 287, 300, 309,
       312, 322, 332, 338, 347, 416, 424, 518, 560, 643, 704, 739, 743, 787, 875, 994, 1143, 1192, 1235, 1584]


def parse_value(text: str):
    text = text.strip()
    try:
        return json.loads(text)
    except json.JSONDecodeError:
        return json.loads(text.replace("'", '"'))


def split_args(text: str) -> dict:
    """'nums = [1,2], target = 3' -> {'nums': [1, 2], 'target': 3}; commas inside brackets or quotes are kept."""
    parts, depth, quote, cur = [], 0, False, ""
    for ch in text:
        if ch == '"':
            quote = not quote
        if not quote and ch in "[{":
            depth += 1
        if not quote and ch in "]}":
            depth -= 1
        if ch == "," and depth == 0 and not quote and re.match(r"\s*\w+\s*=", text[len("".join(parts)) + len(cur) + 1:]):
            parts.append(cur + ",")
            cur = ""
            continue
        cur += ch
    parts.append(cur)
    out = {}
    for p in parts:
        name, _, value = p.rstrip(",").partition("=")
        out[name.strip()] = parse_value(value)
    return out


def examples_for(pid: int, dirs: dict) -> list[dict]:
    text = _fetch(dirs[pid] + "/README_EN.md", full=True)
    text = html.unescape(re.sub(r"<[^>]+>", "", text))
    found = []
    for m in re.finditer(r"Input:\s*(.+?)\n\s*Output:\s*(.+?)\n", text):
        raw_in, raw_out = m.group(1).strip(), m.group(2).strip()
        try:
            args = split_args(raw_in) if "=" in raw_in else {"input": parse_value(raw_in)}
            expected = parse_value(raw_out)
        except (json.JSONDecodeError, ValueError):
            continue  # design-style examples (lists of calls) are skipped
        found.append({"input": args, "output": expected, "raw_input": raw_in, "raw_output": raw_out})
    return found


if __name__ == "__main__":
    dirs = _doocs_dirs()
    data = {}
    for pid in IDS:
        ex = examples_for(pid, dirs)
        data[str(pid)] = ex
        print(pid, len(ex))
    (ROOT / "data" / "official_examples.json").write_text(json.dumps(data, indent=1) + "\n", encoding="utf-8")
