"""Write leetcode/NNNN-slug.py: a self-contained file for every worked problem, ready to paste into LeetCode.

Each file is built from the handbook's own tested code: the solution, every handbook function or class it uses, and
the standard-library imports they need, followed by the small `class Solution` (or design class) that LeetCode calls.
Nothing is written by hand here, so the files can't drift from the tested code; tests/test_judge_ready.py runs every
file against the statement's examples and the random brute-force checks.

    python tools/make_judge_ready.py           # rewrite the folder
    python tools/make_judge_ready.py --check   # exit 1 if the folder is out of date
"""
import inspect
import json
import re
import sys
import textwrap
import types
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(ROOT / "tools"))

import yaml  # noqa: E402

from dsa.worked import load_all  # noqa: E402
from problems import lesson_pages  # noqa: E402

OUT = ROOT / "leetcode"
SIGS = json.loads((ROOT / "data" / "leetcode_signatures.json").read_text(encoding="utf-8"))
EXAMPLES = json.loads((ROOT / "data" / "official_examples.json").read_text(encoding="utf-8"))

# Node classes that LeetCode defines itself: never bundled. RandomNode is the handbook's name for LeetCode's Node.
PROVIDED = {"ListNode": "ListNode", "TreeNode": "TreeNode", "Node": "Node", "RandomNode": "Node"}

# Problems whose registered function is a test adapter (it builds LeetCode's input from the printed example, or
# reads a random distribution). The value names the real solution in the adapter's module.
REAL = {
    133: "clone_graph", 138: "copy_random_list", 141: "has_cycle", 142: "cycle_start",
    235: "lowest_common_ancestor_bst", 236: "lowest_common_ancestor", 278: "first_bad_version",
    297: "Codec", 374: "guess_number", 382: "Solution382", 398: "Solution398", 450: "delete_node",
    528: "Solution528",
}
# LeetCode supplies these as globals; the handbook passes them in as an argument.
JUDGE_API = {278: "isBadVersion", 374: "guess"}


def snake(name: str) -> str:
    return re.sub(r"(?<!^)([A-Z])", r"_\1", name).lower()


def real_object(pid: int, entry: dict):
    fn = entry["fn"]
    if pid in REAL:
        return sys.modules[fn.__module__].__dict__[REAL[pid]]
    return fn


def module_globals(obj) -> dict:
    return sys.modules[obj.__module__].__dict__


def code_names(obj) -> set[str]:
    """Global names a function or class refers to (including nested functions and default values)."""
    codes = []
    if isinstance(obj, type):
        for base in obj.__mro__[:-1]:
            for v in vars(base).values():
                f = v.__func__ if isinstance(v, (staticmethod, classmethod)) else v
                if isinstance(f, types.FunctionType):
                    codes.append(f.__code__)
    else:
        codes.append(inspect.unwrap(obj).__code__)
    names = set()
    while codes:
        c = codes.pop()
        names |= set(c.co_names)
        codes += [k for k in c.co_consts if isinstance(k, types.CodeType)]
    src = inspect.getsource(obj)
    names |= set(re.findall(r"\b[A-Za-z_]\w*\b", src))  # annotations and defaults are evaluated when defined
    return names


def bundle(obj, done: list, imports: set, seen: set) -> None:
    """Add obj's source (after the sources it depends on) to `done`."""
    if id(obj) in seen:
        return
    seen.add(id(obj))
    g = module_globals(obj)
    own = obj.__name__
    for name in sorted(code_names(obj)):
        if name == own or name not in g or name in PROVIDED:
            continue
        value = g[name]
        if isinstance(value, types.ModuleType):
            imports.add(f"import {value.__name__}" + ("" if value.__name__ == name else f" as {name}"))
        elif (isinstance(value, (types.FunctionType, type)) or hasattr(value, "__wrapped__")) \
                and getattr(value, "__module__", "").startswith("dsa."):
            bundle(value, done, imports, seen)
        elif isinstance(value, (types.FunctionType, types.BuiltinFunctionType, type)) and hasattr(value, "__module__"):
            mod = value.__module__
            if mod not in ("builtins",) and not mod.startswith("dsa."):
                imports.add(f"from {mod} import {name}")
        elif isinstance(value, (int, str, float, tuple, frozenset, dict, list, set)) and not name.startswith("__"):
            done.append(f"{name} = {value!r}")
    src = textwrap.dedent(inspect.getsource(obj))
    src = "\n".join(line for line in src.splitlines() if "--8<--" not in line)
    src = re.sub(r"\bRandomNode\b", "Node", src)
    done.append(src.rstrip())


def wrapper(pid: int, entry: dict, obj) -> str:
    sig = SIGS[str(pid)]
    if sig["kind"] == "design":
        name = obj.__name__
        lines = []
        for method in sig["methods"]:
            if method.startswith("_") or method == snake(method):
                continue
            if hasattr(obj, snake(method)) and not hasattr(obj, method):
                lines.append(f"{name}.{method} = {name}.{snake(method)}")
        if sig["class"] != name:
            lines.append(f"{sig['class']} = {name}")
        return "\n".join(lines)
    leet = sig["params"]
    params = inspect.signature(inspect.unwrap(obj)).parameters
    ours = [p for p in params if params[p].default is inspect.Parameter.empty]
    if pid in JUDGE_API:                       # the judge provides the yes/no function as a global
        call = f"{obj.__name__}({', '.join(leet)}, {JUDGE_API[pid]})"
    elif set(leet) <= set(ours):
        call = f"{obj.__name__}({', '.join(f'{p}={p}' for p in leet)})"
    elif len(leet) == len(ours):               # same order, different names (for example start/end)
        call = f"{obj.__name__}({', '.join(leet)})"
    else:
        raise SystemExit(f"{pid}: can't map LeetCode's parameters {leet} onto {ours}")
    return f"class Solution:\n    def {sig['method']}(self, {', '.join(leet)}):\n        return {call}"


def build_file(pid: int, entry: dict, problem: dict, page: str) -> str:
    obj = real_object(pid, entry)
    done, imports = [], set()
    bundle(obj, done, imports, set())
    body = "\n\n\n".join(done)
    wrap = wrapper(pid, entry, obj)
    provided = sorted({PROVIDED[n] for n in PROVIDED if re.search(rf"\b{n}\b", body)})
    head = [f'"""LeetCode {pid}. {problem["title"]} ({problem["difficulty"]})',
            f"https://leetcode.com/problems/{problem['slug']}/",
            "",
            f"Explained in lesson {problem['lesson']}: https://s-masif.github.io/dsa/{page[:-3]}/",
            "Generated from the handbook's tested code by tools/make_judge_ready.py. Paste the whole file into LeetCode."]
    if provided:
        head.append(f"LeetCode defines {', '.join(provided)} itself, so the file doesn't.")
    if pid in JUDGE_API:
        head.append(f"LeetCode provides {JUDGE_API[pid]}() as a global function.")
    head.append('"""')
    parts = ["\n".join(head)]
    if imports:
        parts.append("\n".join(sorted(imports)))
    parts.append(body)
    if wrap:
        parts.append(wrap)
    return "\n\n\n".join(parts) + "\n"


def all_files() -> dict[str, str]:
    problems = {}
    for p in yaml.safe_load((ROOT / "data" / "problems.yaml").read_text(encoding="utf-8")):
        problems.setdefault(p["id"], p)
    pages = lesson_pages()
    worked_in = {}
    for f in sorted((ROOT / "src" / "dsa" / "worked").glob("l*_*.py")):  # sorted: glob order differs between machines
        unit, part = f.stem[1:].split("_")
        for pid in re.findall(r"^@?lc\((\d+)", f.read_text(encoding="utf-8"), re.M):
            worked_in.setdefault(int(pid), f"{int(unit)}.{int(part)}")
    out = {}
    for pid, entries in sorted(load_all().items()):
        p = dict(problems[pid], lesson=worked_in[pid])
        out[f"{pid:04d}-{p['slug']}.py"] = build_file(pid, entries[0], p, pages[p["lesson"]][0])
    return out


if __name__ == "__main__":
    files = all_files()
    if "--check" in sys.argv:
        stale = [n for n, t in files.items() if not (OUT / n).exists() or (OUT / n).read_text(encoding="utf-8") != t]
        extra = [f.name for f in OUT.glob("*.py") if f.name not in files]
        if stale or extra:
            print("leetcode/ is out of date:", (stale + extra)[:10])
            sys.exit(1)
        print(f"leetcode/ is up to date ({len(files)} files)")
        sys.exit(0)
    OUT.mkdir(exist_ok=True)
    for f in OUT.glob("*.py"):
        f.unlink()
    for name, text in files.items():
        (OUT / name).write_text(text, encoding="utf-8")
    print(f"wrote {len(files)} files to leetcode/")
