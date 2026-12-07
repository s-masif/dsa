import random

import pytest

from dsa.u04_arrays import (build_with_join, delete_at, insert_at, letter_counts, rotate_right, trace_insert,
                            transpose)


def test_insert_and_delete_match_list_methods():
    rng = random.Random(4)
    for _ in range(2000):
        ref = [rng.randint(0, 9) for _ in range(rng.randint(0, 10))]
        slots = ref + [None] * 3
        size = len(ref)
        i = rng.randint(0, size)
        v = rng.randint(10, 20)
        size = insert_at(slots, size, i, v)
        ref.insert(i, v)
        assert slots[:size] == ref
        j = rng.randint(0, size - 1)
        size = delete_at(slots, size, j)
        del ref[j]
        assert slots[:size] == ref


def test_insert_errors():
    with pytest.raises(ValueError):
        insert_at([1, 2], 2, 0, 5)
    with pytest.raises(IndexError):
        insert_at([1, None], 1, 3, 5)
    with pytest.raises(IndexError):
        delete_at([1], 1, 1)


def test_rotate():
    assert rotate_right([1, 2, 3, 4, 5, 6, 7], 3) == [5, 6, 7, 1, 2, 3, 4]
    assert rotate_right([], 3) == []
    assert rotate_right([1], 100) == [1]
    rng = random.Random(5)
    for _ in range(500):
        a = [rng.randint(0, 9) for _ in range(rng.randint(1, 12))]
        k = rng.randint(0, 40)
        n = len(a)
        assert rotate_right(a, k) == a[n - k % n:] + a[:n - k % n]


def test_transpose_and_strings():
    assert transpose([[1, 2, 3], [4, 5, 6]]) == [[1, 4], [2, 5], [3, 6]]
    assert transpose([]) == []
    assert build_with_join(["a", "bc"]) == "A BC"
    assert build_with_join([]) == ""
    c = letter_counts("banana")
    assert c[0] == 3 and c[1] == 1 and c[13] == 2 and sum(c) == 6


def test_trace_insert_final_state():
    t = trace_insert([3, 8, 1, 9, 4], 1, 7)
    assert t["steps"][-1]["arrays"]["slots"] == [3, 7, 8, 1, 9, 4]
    assert len(t["steps"]) == 2 + 4  # start, 4 shifts, final write
