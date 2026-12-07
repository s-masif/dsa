import math

from dsa.u02_counting import (DynamicArray, count_doubling_inner, count_halving, count_nested, count_pairs,
                              count_sequential, count_single, linear_search)


def test_exact_counts_used_in_lesson():
    for n in range(0, 200):
        assert count_single(n) == n
        assert count_nested(n) == n * n
        assert count_pairs(n) == n * (n - 1) // 2
        assert count_sequential(n) == n + n * n
        assert count_halving(n) == (0 if n == 0 else math.floor(math.log2(n)) + 1)
        assert count_halving(n) == n.bit_length()
        # 1 + 2 + 4 + ... + 2^k where 2^k <= n  ==  2^(k+1) - 1  <  2n
        if n >= 1:
            k = n.bit_length() - 1
            assert count_doubling_inner(n) == 2 ** (k + 1) - 1
            assert count_doubling_inner(n) < 2 * n


def test_lesson_table_values():
    assert count_halving(1_000_000) == 20
    assert count_pairs(1000) == 499_500


def test_doubling_array_total_copies_below_n():
    for n in range(1, 3000):
        a = DynamicArray()
        for i in range(n):
            a.append(i)
        assert a.slots[:n] == list(range(n))
        # copies = 1 + 2 + 4 + ... + 2^m with 2^m <= n - 1, so copies <= 2(n - 1) - 1 < 2n
        assert a.copies < 2 * n
        assert a.copies + n < 3 * n  # total work: n writes + all copies


def test_linear_search_counts():
    items = [4, 8, 15, 16, 23, 42]
    assert linear_search(items, 4) == (0, 1)  # best case
    assert linear_search(items, 42) == (5, 6)  # worst case when present
    assert linear_search(items, 7) == (-1, 6)  # worst case when absent
    assert linear_search([], 1) == (-1, 0)
    # average over all present targets is (n + 1) / 2
    total = sum(linear_search(items, t)[1] for t in items)
    assert total / len(items) == (len(items) + 1) / 2


def test_cpython_list_grows_by_a_constant_factor():
    import platform
    import sys

    import pytest

    if platform.python_implementation() != "CPython":
        pytest.skip("growth policy is CPython-specific")
    a, last, caps = [], sys.getsizeof([]), []
    for i in range(200_000):
        a.append(i)
        size = sys.getsizeof(a)
        if size != last:
            caps.append(size)
            last = size
    ratios = [caps[i + 1] / caps[i] for i in range(len(caps) - 5, len(caps) - 1)]
    assert all(1.1 < r < 1.2 for r in ratios), ratios  # "about one eighth" in lesson 2.3
