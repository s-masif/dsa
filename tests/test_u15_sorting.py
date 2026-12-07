import itertools
import random

from dsa.u15_sorting import (count_inversions, counting_sort, kth_smallest, merge, merge_sort, partition, quicksort,
                             trace_merge, trace_partition)

rng = random.Random(18)


def test_merge_sort_and_stability():
    for _ in range(2000):
        a = [rng.randint(-20, 20) for _ in range(rng.randint(0, 25))]
        assert merge_sort(a) == sorted(a)
    pairs = [(rng.randint(0, 3), i) for i in range(50)]

    class K:  # compare only by the first field, to observe stability
        def __init__(self, p):
            self.p = p

        def __le__(self, o):
            return self.p[0] <= o.p[0]

        def __lt__(self, o):
            return self.p[0] < o.p[0]

    out = [k.p for k in merge_sort([K(p) for p in pairs])]
    assert out == sorted(pairs, key=lambda p: p[0])  # Python's sort is stable too


def test_inversions():
    for _ in range(1000):
        a = [rng.randint(0, 9) for _ in range(rng.randint(0, 12))]
        ref = sum(1 for i, j in itertools.combinations(range(len(a)), 2) if a[i] > a[j])
        assert count_inversions(a) == ref


def test_partition_property():
    for _ in range(2000):
        a = [rng.randint(0, 9) for _ in range(rng.randint(1, 12))]
        b = a[:]
        p = partition(b, 0, len(b) - 1)
        assert sorted(b) == sorted(a)
        assert all(x < b[p] for x in b[:p]) and all(x >= b[p] for x in b[p + 1:])


def test_quicksort_and_select():
    for _ in range(2000):
        a = [rng.randint(-9, 9) for _ in range(rng.randint(0, 25))]
        b = a[:]
        quicksort(b, rng=rng)
        assert b == sorted(a)
        if a:
            k = rng.randint(1, len(a))
            assert kth_smallest(a, k, rng=rng) == sorted(a)[k - 1]
    big = [7] * 500  # all equal: still correct (this Lomuto version is slow but finishes)
    quicksort(big, rng=rng)
    assert big == [7] * 500


def test_counting_sort():
    for _ in range(1000):
        a = [rng.randint(0, 15) for _ in range(rng.randint(0, 30))]
        assert counting_sort(a, 15) == sorted(a)


def test_traces():
    assert trace_merge([2, 5, 8, 9], [1, 5, 6, 10])["steps"][-1]["arrays"]["out"] == [1, 2, 5, 5, 6, 8, 9, 10]
    t = trace_partition([7, 2, 9, 4, 1, 8, 5])
    final = t["steps"][-1]["arrays"]["a"]
    p = final.index(5)
    assert all(x < 5 for x in final[:p]) and all(x >= 5 for x in final[p + 1:])
