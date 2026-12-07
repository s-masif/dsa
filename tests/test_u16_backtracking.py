import itertools
import random

from dsa.u16_backtracking import (combination_sum, combinations, count_n_queens, permutations, subsets,
                                  subsets_with_duplicates, trace_subsets, word_exists)

rng = random.Random(19)


def as_set(lists):
    return sorted(tuple(x) for x in lists)


def test_subsets_and_combinations():
    for n in range(0, 7):
        nums = list(range(10, 10 + n))
        got = subsets(nums)
        assert len(got) == 2 ** n
        assert as_set(got) == as_set(c for r in range(n + 1) for c in itertools.combinations(nums, r))
        for k in range(0, n + 1):
            assert combinations(n, k) == [list(c) for c in itertools.combinations(range(1, n + 1), k)]


def test_permutations():
    for n in range(0, 6):
        nums = list(range(n))
        assert permutations(nums) == [list(p) for p in itertools.permutations(nums)]


def test_subsets_with_duplicates():
    for _ in range(500):
        a = [rng.randint(1, 3) for _ in range(rng.randint(0, 7))]
        got = subsets_with_duplicates(a)
        ref = {tuple(sorted(c)) for r in range(len(a) + 1) for c in itertools.combinations(a, r)}
        assert len(got) == len(ref) and {tuple(x) for x in got} == ref


def test_combination_sum():
    assert as_set(combination_sum([2, 3, 6, 7], 7)) == [(2, 2, 3), (7,)]
    assert combination_sum([2], 1) == []
    for _ in range(300):
        cands = rng.sample(range(2, 9), rng.randint(1, 4))
        t = rng.randint(1, 16)
        ref = set()
        for r in range(1, t // min(cands) + 1):
            for c in itertools.combinations_with_replacement(sorted(cands), r):
                if sum(c) == t:
                    ref.add(c)
        got = combination_sum(cands, t)
        assert len(got) == len(ref) and {tuple(x) for x in got} == ref


def test_n_queens():
    assert [count_n_queens(n) for n in range(1, 9)] == [1, 0, 0, 2, 10, 4, 40, 92]


def test_word_search():
    board = [list("ABCE"), list("SFCS"), list("ADEE")]
    assert word_exists([row[:] for row in board], "ABCCED")
    assert word_exists([row[:] for row in board], "SEE")
    assert not word_exists([row[:] for row in board], "ABCB")  # may not reuse a cell
    b = [row[:] for row in board]
    word_exists(b, "ABCCED")
    assert b == board  # the board is restored


def test_trace():
    t = trace_subsets([1, 2, 3])
    assert sum(1 for s in t["steps"] if s["note"].startswith("All decided")) == 8


def test_permutations_unique_rule():
    from dsa.u16_backtracking import permutations_unique
    for _ in range(300):
        a = [rng.randint(1, 3) for _ in range(rng.randint(0, 6))]
        got = permutations_unique(a)
        ref = set(itertools.permutations(a))
        assert len(got) == len(ref) and {tuple(p) for p in got} == ref
