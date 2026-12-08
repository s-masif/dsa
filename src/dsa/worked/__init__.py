"""Worked LeetCode problems, one module per lesson (l06_1.py is lesson 6.1).

Each solution is registered with @lc so tests/test_worked.py can check it, without any per-problem test code, against:
  * the examples printed in the problem statement (data/official_examples.json), and
  * a slow, obviously-correct brute force on random inputs, when one is given.
"""
from __future__ import annotations

REGISTRY: dict[int, list[dict]] = {}


def lc(pid: int, *, compare: str = "eq", args: dict | None = None, result: str | None = None,
       brute=None, gen=None, trials: int = 300, examples: bool = True, note: str = ""):
    """Register a solution to LeetCode problem `pid`.

    compare: "eq", "sorted" (order of the list doesn't matter), "sets" (list of lists, order of both levels
             doesn't matter), "float" (within 1e-5), "kprefix_sorted", "valid" (several answers are
             allowed: `brute(answer, **inputs)` is a checker that returns True for a correct answer), or "design" (the solution is a class; the
             examples are LeetCode's call sequences, and `gen(rng)` returns (ops, args) for comparing with a brute
             class that has the same methods).
    args:    {parameter name: "list_node" | "tree"} converts the example's list into nodes before the call.
    result:  "list_node" | "tree" converts the returned nodes back into a list for comparing;
             "arg:nums" compares the argument after an in-place change; "kprefix:nums" compares the returned count k
             together with nums[:k] (LeetCode's "k, nums = [...]" output).
    brute:   function with the same parameters that is slow but plainly correct.
    gen:     function(rng) -> dict of keyword arguments, for random tests against brute.
    examples: False when the statement's examples can't be parsed (design-style or in-place output); `note` says why.
    """
    def deco(fn):
        REGISTRY.setdefault(pid, []).append(dict(fn=fn, compare=compare, args=args or {}, result=result,
                                                 brute=brute, gen=gen, trials=trials, examples=examples,
                                                 note=note))
        return fn
    return deco


def load_all() -> dict[int, list[dict]]:
    import importlib
    import pkgutil
    for m in pkgutil.iter_modules(__path__):
        importlib.import_module(f"{__name__}.{m.name}")
    return REGISTRY
