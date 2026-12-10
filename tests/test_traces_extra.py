"""The round-3 traces must end where the tested solutions end."""
from dsa.traces_extra import TRACES, trace_cyclic_sort, trace_kahn, trace_lifting_table, trace_margin_table, trace_subset_sums
from dsa.worked.l06_3 import first_missing_positive
from dsa.worked.l16_3 import subset_sums
from dsa.worked.l29_2 import best_margin
from dsa.worked.l33_2 import TreeAncestor


def test_traces_agree_with_solutions():
    assert trace_cyclic_sort([3, 4, -1, 1])["result"] == first_missing_positive([3, 4, -1, 1]) == 2
    assert trace_cyclic_sort([1, 2, 0])["result"] == first_missing_positive([1, 2, 0])
    assert trace_subset_sums([3, -2, 5])["result"] == subset_sums([3, -2, 5])
    assert trace_margin_table([1, 5, 233, 7])["result"] == best_margin([1, 5, 233, 7])
    parent = [-1, 0, 1, 2, 3, 4, 5, 6]
    rows = trace_lifting_table(parent)["result"]
    t = TreeAncestor(len(parent), parent)
    for j, row in enumerate(rows):
        assert row == [t.get_kth_ancestor(v, 1 << j) for v in range(len(parent))]
    order = trace_kahn(6, [[0, 2], [1, 2], [2, 3], [2, 4], [3, 5], [4, 5]])["result"]
    pos = {v: i for i, v in enumerate(order)}
    assert sorted(order) == list(range(6)) and all(pos[a] < pos[b] for a, b in [[0, 2], [1, 2], [2, 3], [2, 4], [3, 5], [4, 5]])


def test_all_traces_build():
    import json
    for make in TRACES.values():
        json.dumps(make(), allow_nan=False)
