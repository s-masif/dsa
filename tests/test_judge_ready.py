"""Every file in leetcode/ is up to date with the tested code, and passes the same checks as the worked solution:
the statement's examples and the random brute-force comparisons, called the way LeetCode calls it."""
import inspect
import json
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
import make_judge_ready as mj  # noqa: E402
import test_worked as tw  # noqa: E402

from dsa.u11_linked_lists import ListNode  # noqa: E402
from dsa.u17_trees import TreeNode  # noqa: E402

FILES = mj.all_files()
BY_PID = {int(name[:4]): name for name in FILES}
SIGS = json.loads((ROOT / "data" / "leetcode_signatures.json").read_text())


def test_folder_is_up_to_date():
    on_disk = {f.name: f.read_text(encoding="utf-8") for f in (ROOT / "leetcode").glob("*.py")}
    assert on_disk == FILES, "run python tools/make_judge_ready.py"


def load(pid, entry):
    ns = {"__name__": f"leetcode_{pid}", "ListNode": ListNode, "TreeNode": TreeNode}
    g = sys.modules[entry["fn"].__module__].__dict__
    for node_name in ("Node", "RandomNode"):           # LeetCode's Node, in the shape the adapter builds
        if node_name in g:
            ns["Node"] = g[node_name]
    exec(compile(FILES[BY_PID[pid]], BY_PID[pid], "exec"), ns)  # our own generated file
    return ns


def run_checks(pid, i, entry):
    for check in (tw.test_official_examples, tw.test_against_brute_force):
        try:
            check(pid, i, entry)
        except pytest.skip.Exception:
            pass


@pytest.mark.parametrize("pid", sorted(BY_PID), ids=[f"lc{p}" for p in sorted(BY_PID)])
def test_judge_ready_file(pid, monkeypatch):
    entry = tw.REG[pid][0]
    sig = SIGS[str(pid)]
    ns = load(pid, entry)
    if sig["kind"] == "design":
        cls = ns[sig["class"]]
        for method in sig["methods"]:
            if not method.startswith("_") and hasattr(cls, tw.snake(method)):
                assert hasattr(cls, method), f"{sig['class']} has no {method}"
        for ex in tw.EXAMPLES.get(str(pid), []):
            if ex.get("design"):
                assert all(hasattr(cls, op) for op in ex["ops"][1:]), ex["ops"]
    if pid in mj.REAL:                                  # the adapter stays; the real solution inside it is swapped
        module = sys.modules[entry["fn"].__module__]
        if sig["kind"] == "design":
            bridge = ns[sig["class"]]
        elif pid in mj.JUDGE_API:
            def bridge(n, judge, _ns=ns, _api=mj.JUDGE_API[pid], _m=sig["method"]):
                _ns[_api] = judge
                return getattr(_ns["Solution"](), _m)(n)
        else:
            def bridge(*args, _ns=ns, _m=sig["method"]):
                return getattr(_ns["Solution"](), _m)(*args)
        monkeypatch.setattr(module, mj.REAL[pid], bridge)
        run_checks(pid, 0, entry)
        return
    if sig["kind"] == "design":
        run_checks(pid, 0, dict(entry, fn=ns[sig["class"]]))
        return
    leet = sig["params"]
    ours = [p for p, v in inspect.signature(inspect.unwrap(entry["fn"])).parameters.items()
            if v.default is inspect.Parameter.empty]

    def via_leetcode(**kw):
        method = getattr(ns["Solution"](), sig["method"])
        if set(leet) <= set(kw):
            return method(**{p: kw[p] for p in leet})
        return method(*[kw[p] for p in ours])
    run_checks(pid, 0, dict(entry, fn=via_leetcode))
