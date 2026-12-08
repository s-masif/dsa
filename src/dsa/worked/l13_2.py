"""Lesson 13.2 worked problems: intervals."""
from dsa.u13_intervals import insert_interval, merge_intervals
from dsa.worked import lc


def _covered(intervals):
    """Points covered, doubled so that touching closed intervals [1,2],[2,3] share the point 2."""
    return {x for a, b in intervals for x in range(2 * a, 2 * b + 1)}


def _merge_brute(intervals):
    points = sorted(_covered(intervals))
    out = []
    for p in points:
        if out and p == out[-1][1] + 1:
            out[-1][1] = p
        else:
            out.append([p, p])
    return [[a // 2, b // 2] for a, b in out]


def _gen_intervals(rng, n_max=7, span=15):
    out = []
    for _ in range(rng.randint(1, n_max)):
        a = rng.randint(0, span)
        out.append([a, rng.randint(a, span)])
    return out


lc(56, brute=_merge_brute, gen=lambda rng: {"intervals": _gen_intervals(rng)})(merge_intervals)


def insert(intervals: list[list[int]], newInterval: list[int]) -> list[list[int]]:  # noqa: N803
    return insert_interval(intervals, newInterval)


def _gen_insert(rng):
    return {"intervals": _merge_brute(_gen_intervals(rng)), "newInterval": _gen_intervals(rng, 1)[0]}


lc(57, brute=lambda intervals, newInterval: _merge_brute(intervals + [newInterval]),  # noqa: N803
   gen=_gen_insert)(insert)


# --8<-- [start:lc986]
def interval_intersection(firstList: list[list[int]], secondList: list[list[int]]) -> list[list[int]]:  # noqa: N803
    i = j = 0
    out = []
    while i < len(firstList) and j < len(secondList):
        lo = max(firstList[i][0], secondList[j][0])    # the later start
        hi = min(firstList[i][1], secondList[j][1])    # the earlier end
        if lo <= hi:
            out.append([lo, hi])                       # they overlap on [lo, hi]
        # The interval that ends first can't meet anything else in the other list; move past it.
        if firstList[i][1] < secondList[j][1]:
            i += 1
        else:
            j += 1
    return out
# --8<-- [end:lc986]


def _intersection_brute(firstList, secondList):  # noqa: N803
    return sorted([max(a, c), min(b, d)] for a, b in firstList for c, d in secondList if max(a, c) <= min(b, d))


def _gen_disjoint(rng):
    out, x = [], rng.randint(0, 3)
    for _ in range(rng.randint(0, 4)):
        a = x
        b = a + rng.randint(0, 4)
        out.append([a, b])
        x = b + rng.randint(1, 3)   # pairwise disjoint and sorted, as the problem promises
    return out


lc(986, brute=_intersection_brute,
   gen=lambda rng: {"firstList": _gen_disjoint(rng), "secondList": _gen_disjoint(rng)})(interval_intersection)


# --8<-- [start:lc2406]
def min_groups(intervals: list[list[int]]) -> int:
    events = []
    for left, right in intervals:
        events.append((left, 1))        # the interval starts
        events.append((right + 1, -1))  # closed interval: it still occupies `right`, so it ends just after
    events.sort()                       # at equal times, -1 sorts before +1
    open_now = most = 0
    for _, change in events:
        open_now += change
        most = max(most, open_now)
    return most                         # groups needed = the most intervals sharing one point
# --8<-- [end:lc2406]


def _groups_brute(intervals):
    return max(sum(a <= x <= b for a, b in intervals) for x in range(min(a for a, _ in intervals),
                                                                    max(b for _, b in intervals) + 1))


lc(2406, brute=_groups_brute, gen=lambda rng: {"intervals": _gen_intervals(rng, 8, 12)})(min_groups)
