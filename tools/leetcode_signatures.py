"""Record LeetCode's Python method signature for every worked problem in data/leetcode_signatures.json.

The signature (class name, method names and parameter names) is read as text from the problem's README in
doocs/leetcode (the starter code LeetCode shows). Nothing from that repository is executed or copied into the
handbook; only names are stored. Run after adding worked problems:  python tools/leetcode_signatures.py
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
sys.path.insert(0, str(ROOT / "src"))
from problems import _doocs_dirs, _fetch  # noqa: E402

from dsa.worked import load_all  # noqa: E402

OUT = ROOT / "data" / "leetcode_signatures.json"


def params(arglist: str) -> list[str]:
    names = []
    depth, cur = 0, ""
    for ch in arglist + ",":            # split on top-level commas only (annotations contain brackets)
        if ch in "[(":
            depth += 1
        elif ch in "])":
            depth -= 1
        if ch == "," and depth == 0:
            name = cur.split(":")[0].split("=")[0].strip()
            if name and name != "self":
                names.append(name)
            cur = ""
        else:
            cur += ch
    return names


def signature(pid: int) -> dict:
    text = _fetch(_doocs_dirs()[pid] + "/README_EN.md", full=True)
    code = re.search(r"#### Python3\s*```python\n(.*?)```", text, re.S).group(1)
    code = re.sub(r'"""(.*?)"""', "", code, flags=re.S)             # drop docstrings and commented node classes
    classes = re.findall(r"^class (\w+)\b.*?:\n((?:[ \t]+.*\n|\n)*)", code, re.M)
    main = [c for c in classes if c[0] == "Solution"]
    if main:
        name, body = main[0]
        if re.search(r"^    def __init__\(", body, re.M):                # e.g. 382: a class LeetCode calls 'Solution'
            return {"kind": "design", "class": "Solution", "methods": methods_of(body)}
        m = re.search(r"^    def (\w+)\(\s*self,?\s*(.*?)\)\s*(?:->\s*(.*?))?:\s*$", body, re.M | re.S)
        return {"kind": "function", "method": m.group(1), "params": params(m.group(2))}
    name, body = classes[-1]                                         # a design problem: the last class is LeetCode's
    return {"kind": "design", "class": name, "methods": methods_of(body)}


def methods_of(body: str) -> dict:
    return {m.group(1): params(m.group(2))
            for m in re.finditer(r"^    def (\w+)\(\s*self,?\s*(.*?)\)\s*(?:->\s*.*?)?:\s*$", body, re.M | re.S)}


if __name__ == "__main__":
    sigs = {str(pid): signature(pid) for pid in sorted(load_all())}
    OUT.write_text(json.dumps(sigs, indent=1, sort_keys=True) + "\n", encoding="utf-8")
    print(f"wrote {len(sigs)} signatures")
