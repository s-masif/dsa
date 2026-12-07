import bisect
import math
import random

from dsa.u12_binary_search import (binary_search, find_min_rotated, first_true, lower_bound, min_eating_speed,
                                   search_rotated, trace_binary_search, upper_bound)

rng = random.Random(15)


def test_binary_search_and_bounds():
    assert binary_search([], 1) == -1 and lower_bound([], 1) == 0 and upper_bound([], 1) == 0
    for _ in range(5000):
        a = sorted(rng.randint(-10, 10) for _ in range(rng.randint(0, 15)))
        t = rng.randint(-12, 12)
        i = binary_search(a, t)
        assert (i == -1 and t not in a) or (a[i] == t)
        assert lower_bound(a, t) == bisect.bisect_left(a, t)
        assert upper_bound(a, t) == bisect.bisect_right(a, t)


def test_iteration_bound():
    for n in range(1, 300):
        a = list(range(n))
        for t in (-1, 0, n // 2, n - 1, n):
            steps = [s for s in trace_binary_search(a, t)["steps"] if "pointers" in s]
            assert len(steps) <= n.bit_length()  # floor(log2 n) + 1


def test_first_true_and_koko():
    for _ in range(1000):
        lo, hi = sorted(rng.randint(-20, 20) for _ in range(2))
        cut = rng.randint(lo, hi + 1)
        assert first_true(lo, hi, lambda x: x >= cut) == cut
    assert min_eating_speed([3, 6, 7, 11], 8) == 4
    assert min_eating_speed([30, 11, 23, 4, 20], 5) == 30
    assert min_eating_speed([30, 11, 23, 4, 20], 6) == 23
    for _ in range(500):
        piles = [rng.randint(1, 30) for _ in range(rng.randint(1, 6))]
        h = rng.randint(len(piles), 40)
        ref = next(k for k in range(1, max(piles) + 1) if sum(math.ceil(p / k) for p in piles) <= h)
        assert min_eating_speed(piles, h) == ref


def test_rotated():
    assert find_min_rotated([3, 4, 5, 1, 2]) == 1 and find_min_rotated([11, 13, 15, 17]) == 11
    assert search_rotated([4, 5, 6, 7, 0, 1, 2], 0) == 4 and search_rotated([4, 5, 6, 7, 0, 1, 2], 3) == -1
    assert search_rotated([1], 0) == -1
    for _ in range(3000):
        a = sorted(rng.sample(range(-20, 20), rng.randint(1, 12)))
        k = rng.randint(0, len(a) - 1)
        r = a[k:] + a[:k]
        assert find_min_rotated(r) == min(r)
        t = rng.randint(-22, 22)
        i = search_rotated(r, t)
        assert (i == -1 and t not in r) or r[i] == t
