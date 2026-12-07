import itertools
import math
import random

from dsa.u08_prefix import (apply_range_adds, build_grid_prefix, build_prefix, count_subarrays_with_sum, grid_sum,
                            max_product_subarray, max_subarray, max_subarray_brute, product_except_self,
                            range_sum, trace_kadane, trace_prefix, trace_subarray_sum)

rng = random.Random(12)


def test_prefix_and_range_sum():
    assert build_prefix([]) == [0]
    for _ in range(1000):
        a = [rng.randint(-9, 9) for _ in range(rng.randint(1, 15))]
        p = build_prefix(a)
        l = rng.randint(0, len(a) - 1)
        r = rng.randint(l, len(a) - 1)
        assert range_sum(p, l, r) == sum(a[l:r + 1])


def test_product_except_self():
    assert product_except_self([1, 2, 3, 4]) == [24, 12, 8, 6]
    assert product_except_self([-1, 1, 0, -3, 3]) == [0, 0, 9, 0, 0]
    for _ in range(1000):
        a = [rng.randint(-3, 3) for _ in range(rng.randint(2, 8))]
        assert product_except_self(a) == [math.prod(a[:i] + a[i + 1:]) for i in range(len(a))]


def test_count_subarrays_with_sum():
    assert count_subarrays_with_sum([1, 1, 1], 2) == 2
    assert count_subarrays_with_sum([1, 2, 3], 3) == 2
    assert count_subarrays_with_sum([], 0) == 0
    for _ in range(2000):
        a = [rng.randint(-4, 4) for _ in range(rng.randint(0, 12))]
        k = rng.randint(-5, 5)
        ref = sum(1 for i in range(len(a)) for j in range(i + 1, len(a) + 1) if sum(a[i:j]) == k)
        assert count_subarrays_with_sum(a, k) == ref


def test_difference_array():
    assert apply_range_adds(5, [(1, 3, 2), (2, 4, 3), (0, 2, -2)]) == [-2, 0, 3, 5, 3]
    for _ in range(1000):
        n = rng.randint(1, 10)
        ups = []
        for _ in range(rng.randint(0, 6)):
            l = rng.randint(0, n - 1)
            ups.append((l, rng.randint(l, n - 1), rng.randint(-5, 5)))
        ref = [0] * n
        for l, r, v in ups:
            for i in range(l, r + 1):
                ref[i] += v
        assert apply_range_adds(n, ups) == ref


def test_grid_prefix():
    for _ in range(300):
        R, C = rng.randint(1, 5), rng.randint(1, 5)
        g = [[rng.randint(-5, 5) for _ in range(C)] for _ in range(R)]
        P = build_grid_prefix(g)
        r1, r2 = sorted(rng.randint(0, R - 1) for _ in range(2))
        c1, c2 = sorted(rng.randint(0, C - 1) for _ in range(2))
        assert grid_sum(P, r1, c1, r2, c2) == sum(g[r][c] for r in range(r1, r2 + 1) for c in range(c1, c2 + 1))


def test_kadane_and_product():
    assert max_subarray([-2, 1, -3, 4, -1, 2, 1, -5, 4]) == 6
    assert max_subarray([-3, -1, -2]) == -1 and max_subarray([5]) == 5
    assert max_product_subarray([2, 3, -2, 4]) == 6 and max_product_subarray([-2, 0, -1]) == 0
    assert max_product_subarray([-2, 3, -4]) == 24
    for _ in range(3000):
        a = [rng.randint(-6, 6) for _ in range(rng.randint(1, 12))]
        assert max_subarray(a) == max_subarray_brute(a)
        ref = max(math.prod(a[i:j]) for i, j in itertools.combinations(range(len(a) + 1), 2))
        assert max_product_subarray(a) == ref


def test_traces():
    assert trace_prefix([3, 1, 4, 1, 5, 9])["steps"][-1]["note"].endswith("= 6.")
    s = trace_subarray_sum([1, 2, -1, 2, 1, -2, 3], 3)
    assert s["steps"][-1]["vars"]["count"] == count_subarrays_with_sum([1, 2, -1, 2, 1, -2, 3], 3)
    k = trace_kadane([-2, 1, -3, 4, -1, 2, 1, -5, 4])
    assert k["steps"][-1]["vars"]["best"] == 6
