"""Check every worked LeetCode solution in src/dsa/worked.

1. The problem number must be one of the verified problems in data/problems.yaml (no made-up numbers).
2. The solution must reproduce the examples printed in the problem statement.
3. If a brute force is given, the solution must agree with it on random inputs (fixed seed, so runs repeat).
"""
import copy
import json
import math
import random
import re
from pathlib import Path

import pytest
import yaml

from dsa.u11_linked_lists import from_list, to_list
from dsa.u17_trees import build
from dsa.worked import load_all

ROOT = Path(__file__).resolve().parents[1]
REG = load_all()
EXAMPLES = json.loads((ROOT / "data" / "official_examples.json").read_text())
VERIFIED = {p["id"]: p for p in yaml.safe_load((ROOT / "data" / "problems.yaml").read_text())}
ENTRIES = [(pid, i, e) for pid, es in sorted(REG.items()) for i, e in enumerate(es)]
IDS = [f"lc{pid}-{e['fn'].__name__}" for pid, i, e in ENTRIES]


def tree_to_list(root):
    out, q = [], [root]
    while q:
        node = q.pop(0)
        if node is None:
            out.append(None)
            continue
        out.append(node.val)
        q += [node.left, node.right]
    while out and out[-1] is None:
        out.pop()
    return out


def snake(name):
    return re.sub(r"(?<!^)([A-Z])", r"_\1", name).lower()


def run_design(cls, ops, args):
    """Replay LeetCode's design example: ops[0] constructs, the rest are method calls (camelCase -> snake_case)."""
    obj = cls(*args[0])
    out = [None]
    for op, a in zip(ops[1:], args[1:]):
        out.append(getattr(obj, snake(op))(*a))
    return out


def design_equal(got, want):
    """Results of a call sequence; floats (printed with 5 decimals) are compared within 1e-5."""
    return len(got) == len(want) and all(
        math.isclose(g, w, abs_tol=1e-5) if isinstance(w, float) else g == w for g, w in zip(got, want))


def call(entry, kwargs):
    """Run the solution; for in-place problems ("arg:NAME" / "kprefix:NAME") read the result from the argument."""
    value = entry["fn"](**kwargs)
    mode = entry["result"] or ""
    if mode.startswith("arg:"):
        name = mode[4:]
        kind = entry["args"].get(name)
        if kind == "list_node":
            return to_list(kwargs[name])
        if kind == "tree":
            return tree_to_list(kwargs[name])
        return kwargs[name]
    if mode.startswith("kprefix:"):
        return {"k": value, "prefix": kwargs[mode[8:]][:value]}
    return value


def prepare(entry, kwargs):
    kwargs = copy.deepcopy(kwargs)
    for name, kind in entry["args"].items():
        kwargs[name] = from_list(kwargs[name]) if kind == "list_node" else build(kwargs[name])
    return kwargs


def finish(entry, value):
    if entry["result"] == "list_node":
        return to_list(value)
    if entry["result"] == "tree":
        return tree_to_list(value)
    return value


def same(mode, got, want):
    if mode == "sorted":
        return sorted(got) == sorted(want)
    if mode == "sets":
        return sorted(sorted(x) for x in got) == sorted(sorted(x) for x in want)
    if mode == "kprefix_sorted":
        return got["k"] == want["k"] and sorted(got["prefix"]) == sorted(want["prefix"])
    if mode == "float":
        return math.isclose(got, want, rel_tol=1e-5, abs_tol=1e-5)
    return got == want


@pytest.mark.parametrize("pid,i,entry", ENTRIES, ids=IDS)
def test_problem_number_is_verified(pid, i, entry):
    assert pid in VERIFIED, f"{pid} is not in data/problems.yaml"
    assert not VERIFIED[pid].get("premium"), "worked problems must be free to open"


@pytest.mark.parametrize("pid,i,entry", ENTRIES, ids=IDS)
def test_official_examples(pid, i, entry):
    if not entry["examples"]:
        assert entry["note"] and entry["brute"], "a solution without examples needs a reason and a brute force"
        pytest.skip(entry["note"])
    examples = EXAMPLES.get(str(pid))
    assert examples, f"no examples stored for {pid}; run tools/official_examples.py"
    for ex in examples:
        if ex.get("design"):
            assert entry["compare"] == "design", "this problem's examples are a sequence of calls on a class"
            got = run_design(entry["fn"], ex["ops"], ex["args"])
            assert design_equal(got, ex["output"]), (ex["raw_input"], ex["raw_output"], got)
            continue
        got = finish(entry, call(entry, prepare(entry, ex["input"])))
        if entry["compare"] == "valid":  # several answers are allowed: brute(answer, **inputs) says if this one is
            assert entry["brute"](got, **prepare(entry, ex["input"])), (ex["raw_input"], got)
            continue
        assert same(entry["compare"], got, ex["output"]), (ex["raw_input"], got, ex["raw_output"])


@pytest.mark.parametrize("pid,i,entry", ENTRIES, ids=IDS)
def test_against_brute_force(pid, i, entry):
    if entry["brute"] is None:
        pytest.skip("no brute force for this one")
    rng = random.Random(pid * 1000 + i)
    if entry["compare"] == "design":  # gen gives (ops, args); the brute is another class with the same methods
        for _ in range(entry["trials"]):
            ops, args = entry["gen"](rng)
            assert run_design(entry["fn"], ops, args) == run_design(entry["brute"], ops, args), (ops, args)
        return
    if entry["compare"] == "valid":
        for _ in range(entry["trials"]):
            kw = entry["gen"](rng)
            got = finish(entry, call(entry, prepare(entry, kw)))
            assert entry["brute"](got, **prepare(entry, kw)), (kw, got)
        return
    for _ in range(entry["trials"]):
        kw = entry["gen"](rng)
        want = finish(entry, call(dict(entry, fn=entry["brute"]), prepare(entry, kw)))
        got = finish(entry, call(entry, prepare(entry, kw)))
        assert same(entry["compare"], got, want), (kw, got, want)
