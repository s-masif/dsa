"""Print the Python solutions that doocs/leetcode gives for a problem (research before writing our own).

    python tools/ref_solution.py 11 15

doocs/leetcode is licensed CC BY-SA 4.0. We read these to check our approach against an established solution;
we do not copy them into the handbook.
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from problems import _doocs_dirs, _fetch  # noqa: E402

dirs = _doocs_dirs()
for arg in sys.argv[1:]:
    text = _fetch(dirs[int(arg)] + "/README_EN.md", full=True)
    sols = re.split(r"\n### Solution", text)[1:]
    print(f"===== {arg} {dirs[int(arg)].split('/')[-1]}")
    for s in sols:
        head = s.splitlines()[0]
        body = s.split("#### Python3", 1)
        if len(body) < 2:
            continue
        code = re.search(r"```python\n(.*?)```", body[1], re.S)
        explain = re.sub(r"\s+", " ", body[0][len(head):])[:500]
        print(f"--- Solution{head}\n{explain}\n{code.group(1) if code else ''}")
