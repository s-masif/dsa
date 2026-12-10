"""Step-through traces for lessons added in round 3 (6.3, 16.3, 22.1, 29.2, 33.2).

Each trace function performs the same steps as the tested solution it illustrates and records the state after each
step; tests/test_traces_extra.py checks that every trace ends with the tested solution's answer."""
from collections import deque


def trace_cyclic_sort(nums: list[int]) -> dict:
    a, n, steps = nums[:], len(nums), []
    steps.append({"arrays": {"nums": a[:]}, "note": f"Value v belongs at index v − 1. Values outside 1..{n} have no seat."})
    for i in range(n):
        while 1 <= a[i] <= n and a[a[i] - 1] != a[i]:
            home = a[i] - 1
            note = f"nums[{i}] = {a[i]} belongs at index {home}: swap it there."
            a[i], a[home] = a[home], a[i]
            steps.append({"arrays": {"nums": a[:]}, "highlight": {"nums": [i, home]},
                          "pointers": {"i": ["nums", i]}, "note": note})
        why = ("has no seat" if not 1 <= a[i] <= n else "is already seated" if a[i] == i + 1
               else f"is a copy: index {a[i] - 1} already holds {a[i]}")
        steps.append({"arrays": {"nums": a[:]}, "pointers": {"i": ["nums", i]},
                      "note": f"nums[{i}] = {a[i]} {why}. Move on."})
    missing = next((i + 1 for i in range(n) if a[i] != i + 1), n + 1)
    wrong = [i for i in range(n) if a[i] != i + 1]
    steps.append({"arrays": {"nums": a[:]}, "highlight": {"nums": wrong[:1]},
                  "note": f"First seat whose value is wrong: index {missing - 1}, so the first missing positive is {missing}."})
    return {"caption": "Cyclic sort: every value goes to its own seat, then the first wrong seat gives the answer.",
            "arrays": [{"name": "nums", "values": nums[:]}], "steps": steps, "result": missing}


def trace_subset_sums(items: list[int]) -> dict:
    sums, steps = [0], []
    steps.append({"arrays": {"sums": sums[:]}, "note": "Start with the empty subset: sum 0."})
    for x in items:
        old = len(sums)
        sums += [s + x for s in sums]
        steps.append({"arrays": {"sums": sums[:]}, "highlight": {"sums": list(range(old, len(sums)))},
                      "vars": {"item": x}, "note": f"Keep every sum (without {x}) and add a copy with {x} added: {len(sums)} sums."})
    return {"caption": "Listing all subset sums of one half by doubling.", "arrays": [{"name": "sums", "values": [0]}],
            "steps": steps, "result": sums}


def trace_margin_table(values: list[int]) -> dict:
    n = len(values)
    M = [[None] * n for _ in range(n)]
    names = [f"i={i} ({values[i]})" for i in range(n)]
    show = lambda: {names[i]: M[i][:] for i in range(n)}  # noqa: E731
    steps = [{"arrays": show(), "note": "M[i][j] = best margin for the player to move when values[i..j] are left."}]
    for length in range(1, n + 1):
        for i in range(n - length + 1):
            j = i + length - 1
            if i == j:
                M[i][j] = values[i]
                note = f"One value left: take it. Margin {values[i]}."
            else:
                left, right = values[i] - M[i + 1][j], values[j] - M[i][j - 1]
                M[i][j] = max(left, right)
                note = (f"Take {values[i]} (left): {values[i]} − {M[i + 1][j]} = {left}. "
                        f"Take {values[j]} (right): {values[j]} − {M[i][j - 1]} = {right}. Best {M[i][j]}.")
            steps.append({"arrays": show(), "highlight": {names[i]: [j]}, "note": note})
    steps.append({"arrays": show(), "highlight": {names[0]: [n - 1]},
                  "note": f"Whole row: first player's margin is {M[0][n - 1]}."})
    return {"caption": f"Best margins for {values}, filled by interval length.", "layout": "table",
            "columns": [f"j={j}" for j in range(n)], "arrays": [{"name": nm, "values": [None] * n} for nm in names],
            "steps": steps, "result": M[0][n - 1]}


def trace_lifting_table(parent: list[int]) -> dict:
    n = len(parent)
    rows = [parent[:]]
    steps = [{"arrays": {"up[0]": rows[0][:]}, "note": "Row 0 is each node's parent (−1 for the root)."}]
    names = ["up[0]"]
    while (1 << len(rows)) < n:
        prev = rows[-1]
        row = [prev[prev[v]] if prev[v] != -1 else -1 for v in range(n)]
        rows.append(row)
        j = len(rows) - 1
        names.append(f"up[{j}]")
        steps.append({"arrays": {nm: r[:] for nm, r in zip(names, rows)}, "highlight": {names[-1]: list(range(n))},
                      "note": f"up[{j}][v] = up[{j - 1}][up[{j - 1}][v]]: two jumps of {1 << (j - 1)} make a jump of {1 << j}."})
    return {"caption": "Binary lifting table: row j holds the ancestor 2ʲ levels up.", "layout": "table",
            "columns": [str(v) for v in range(n)], "arrays": [{"name": nm, "values": [None] * n} for nm in names],
            "steps": [{"arrays": {**{nm: [None] * n for nm in names}, **s["arrays"]}, **{k: v for k, v in s.items() if k != "arrays"}}
                      for s in steps],
            "result": rows}


def trace_kahn(n: int, edges: list[list[int]]) -> dict:
    graph = [[] for _ in range(n)]
    indeg = [0] * n
    for a, b in edges:
        graph[a].append(b)
        indeg[b] += 1
    order, q = [], deque(v for v in range(n) if indeg[v] == 0)
    steps = [{"arrays": {"in-degree": indeg[:], "order": []}, "highlight": {"in-degree": list(q)},
              "note": f"Count incoming edges. Nodes with none can go first: {list(q)}."}]
    while q:
        u = q.popleft()
        order.append(u)
        freed = []
        for v in graph[u]:
            indeg[v] -= 1
            if indeg[v] == 0:
                q.append(v)
                freed.append(v)
        steps.append({"arrays": {"in-degree": indeg[:], "order": order[:]}, "highlight": {"in-degree": freed},
                      "note": f"Take {u}. Its edges are removed" + (f"; now free: {freed}." if freed else ".")})
    return {"caption": "Kahn's algorithm: repeatedly take a node with nothing left pointing into it.",
            "arrays": [{"name": "in-degree", "values": indeg[:]}, {"name": "order", "values": []}], "steps": steps,
            "result": order}


TRACES = {
    "cyclic-sort": lambda: trace_cyclic_sort([3, 4, -1, 1]),
    "subset-sums": lambda: trace_subset_sums([3, -2, 5]),
    "margin-table": lambda: trace_margin_table([1, 5, 233, 7]),
    "lifting-table": lambda: trace_lifting_table([-1, 0, 1, 2, 3, 4, 5, 6]),
    "kahn": lambda: trace_kahn(6, [[0, 2], [1, 2], [2, 3], [2, 4], [3, 5], [4, 5]]),
}
