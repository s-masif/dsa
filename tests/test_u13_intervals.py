import random

from dsa.u13_intervals import can_attend_all, insert_interval, merge_intervals, min_rooms, trace_merge

rng = random.Random(16)


def covered(intervals, lo=0, hi=30):
    """Set of half-unit points covered by closed intervals (so touching intervals connect)."""
    pts = set()
    for s, e in intervals:
        pts.update(x / 2 for x in range(2 * s, 2 * e + 1))
    return pts


def rand_intervals(k):
    out = []
    for _ in range(k):
        s = rng.randint(0, 20)
        out.append([s, s + rng.randint(0, 6)])
    return out


def test_merge():
    assert merge_intervals([[1, 3], [2, 6], [8, 10], [15, 18]]) == [[1, 6], [8, 10], [15, 18]]
    assert merge_intervals([[1, 4], [4, 5]]) == [[1, 5]]
    assert merge_intervals([]) == []
    for _ in range(2000):
        iv = rand_intervals(rng.randint(0, 8))
        m = merge_intervals(iv)
        assert covered(m) == covered(iv)
        assert all(m[i - 1][1] < m[i][0] for i in range(1, len(m)))  # sorted, disjoint, not touching


def test_insert():
    assert insert_interval([[1, 3], [6, 9]], [2, 5]) == [[1, 5], [6, 9]]
    assert insert_interval([], [5, 7]) == [[5, 7]]
    for _ in range(2000):
        base = merge_intervals(rand_intervals(rng.randint(0, 6)))
        new = rand_intervals(1)[0]
        assert insert_interval(base, new) == merge_intervals(base + [new])


def test_rooms():
    assert min_rooms([[0, 30], [5, 10], [15, 20]]) == 2
    assert min_rooms([[7, 10], [2, 4]]) == 1
    assert min_rooms([[1, 5], [5, 10]]) == 1 and min_rooms([]) == 0
    for _ in range(2000):
        ms = [[s, e] for s, e in rand_intervals(rng.randint(0, 8)) if e > s]
        ref = max([sum(1 for s, e in ms if s <= t < e) for t in range(0, 30)] or [0])
        assert min_rooms(ms) == ref
        assert can_attend_all(ms) == (ref <= 1)


def test_trace():
    t = trace_merge([[8, 10], [1, 3], [2, 6], [15, 18], [9, 12]])
    assert t["steps"][-1]["arrays"]["merged"] == ["[1,6]", "[8,12]", "[15,18]"]
