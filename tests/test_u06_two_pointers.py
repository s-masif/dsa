import itertools
import random

from dsa.u06_two_pointers import (find_duplicate, is_palindrome, max_area, move_zeroes, pair_with_sum,
                                  remove_duplicates, three_sum, trace_pair_with_sum, trace_remove_duplicates)

rng = random.Random(10)


def test_pair_with_sum_vs_brute():
    assert pair_with_sum([], 3) is None and pair_with_sum([3], 6) is None
    for _ in range(3000):
        a = sorted(rng.randint(-15, 15) for _ in range(rng.randint(0, 12)))
        t = rng.randint(-30, 30)
        got = pair_with_sum(a, t)
        exists = any(a[i] + a[j] == t for i, j in itertools.combinations(range(len(a)), 2))
        assert (got is not None) == exists
        if got:
            i, j = got
            assert i < j and a[i] + a[j] == t


def test_palindrome():
    assert is_palindrome("A man, a plan, a canal: Panama")
    assert not is_palindrome("race a car")
    assert is_palindrome("") and is_palindrome(" ") and is_palindrome(".,")
    assert not is_palindrome("0P")
    for _ in range(2000):
        s = "".join(rng.choice("aAb1 ,") for _ in range(rng.randint(0, 10)))
        clean = [c.lower() for c in s if c.isalnum()]
        assert is_palindrome(s) == (clean == clean[::-1])


def test_three_sum_vs_brute():
    assert sorted(three_sum([-1, 0, 1, 2, -1, -4])) == [[-1, -1, 2], [-1, 0, 1]]
    assert three_sum([0, 0, 0, 0]) == [[0, 0, 0]] and three_sum([]) == [] and three_sum([1, -1]) == []
    for _ in range(1500):
        a = [rng.randint(-6, 6) for _ in range(rng.randint(0, 12))]
        ref = {tuple(sorted(c)) for c in itertools.combinations(a, 3) if sum(c) == 0}
        got = three_sum(a)
        assert len(got) == len({tuple(t) for t in got})  # no duplicates
        assert {tuple(t) for t in got} == ref


def test_max_area_vs_brute():
    assert max_area([1, 8, 6, 2, 5, 4, 8, 3, 7]) == 49
    assert max_area([1, 1]) == 1
    for _ in range(2000):
        h = [rng.randint(0, 10) for _ in range(rng.randint(2, 12))]
        ref = max((j - i) * min(h[i], h[j]) for i, j in itertools.combinations(range(len(h)), 2))
        assert max_area(h) == ref


def test_remove_duplicates_and_move_zeroes():
    for _ in range(2000):
        a = sorted(rng.randint(0, 5) for _ in range(rng.randint(0, 12)))
        b = a[:]
        k = remove_duplicates(b)
        assert b[:k] == sorted(set(a))
        z = [rng.choice([0, 0, 1, 2, 3]) for _ in range(rng.randint(0, 12))]
        w = z[:]
        move_zeroes(w)
        nz = [x for x in z if x != 0]
        assert w == nz + [0] * (len(z) - len(nz))


def test_find_duplicate():
    assert find_duplicate([1, 3, 4, 2, 2]) == 2
    assert find_duplicate([3, 1, 3, 4, 2]) == 3
    assert find_duplicate([3, 3, 3, 3, 3]) == 3
    for _ in range(2000):
        n = rng.randint(1, 15)
        dup = rng.randint(1, n)
        vals = list(range(1, n + 1))
        extra = rng.randint(1, n)  # how many copies replace other values (keeps exactly one repeated value)
        a = vals + [dup]
        others = [i for i, v in enumerate(a) if v != dup]
        for i in rng.sample(others, min(extra - 1, len(others))):
            a[i] = dup
        rng.shuffle(a)
        assert find_duplicate(a) == dup


def test_traces():
    t = trace_pair_with_sum([1, 3, 4, 6, 8, 11, 13], 15)
    assert t["steps"][-1]["note"].endswith("Found.")
    d = trace_remove_duplicates([1, 1, 2, 3, 3, 3, 4])
    assert d["steps"][-1]["arrays"]["a"][:4] == [1, 2, 3, 4]


def test_keep_at_most_two_rule():
    from collections import Counter

    from dsa.u06_two_pointers import keep_at_most_two
    for _ in range(2000):
        a = sorted(rng.randint(0, 4) for _ in range(rng.randint(0, 14)))
        b = a[:]
        k = keep_at_most_two(b)
        assert b[:k] == sorted(v for v, c in Counter(a).items() for _ in range(min(c, 2)))
