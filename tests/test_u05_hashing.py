import random
from collections import Counter

from dsa.u05_hashing import (ChainedHashMap, contains_duplicate, group_anagrams, is_anagram, top_k_frequent,
                             trace_two_sum, two_sum, two_sum_brute)


def test_hashmap_matches_dict():
    rng = random.Random(6)
    m, ref = ChainedHashMap(), {}
    for _ in range(5000):
        k = rng.choice([rng.randint(-50, 50), str(rng.randint(0, 30)), (rng.randint(0, 3), "t")])
        v = rng.random()
        m.put(k, v)
        ref[k] = v
    assert m.size == len(ref)
    for k, v in ref.items():
        assert m.get(k) == v
    assert m.get("missing", 7) == 7
    assert max(len(b) for b in m.buckets) <= 12  # buckets stay short after growth


def test_contains_duplicate():
    assert contains_duplicate([1, 2, 3, 1])
    assert not contains_duplicate([1, 2, 3])
    assert not contains_duplicate([])
    rng = random.Random(7)
    for _ in range(1000):
        a = [rng.randint(0, 20) for _ in range(rng.randint(0, 15))]
        assert contains_duplicate(a) == (len(set(a)) != len(a))


def test_two_sum():
    assert two_sum([2, 7, 11, 15], 9) == [0, 1]
    assert two_sum([3, 3], 6) == [0, 1]
    assert two_sum([3, 2, 4], 6) == [1, 2]  # must not use 3 twice
    assert two_sum([1, 2], 7) == []
    rng = random.Random(8)
    for _ in range(3000):
        a = [rng.randint(-10, 10) for _ in range(rng.randint(0, 12))]
        t = rng.randint(-20, 20)
        got, ref = two_sum(a, t), two_sum_brute(a, t)
        assert bool(got) == bool(ref)
        if got:
            i, j = got
            assert i < j and a[i] + a[j] == t


def test_trace_two_sum():
    t = trace_two_sum([2, 7, 11, 15, 3, 6], 9)
    assert "answer [0, 1]" in t["steps"][-1]["note"]


def test_anagrams():
    assert is_anagram("anagram", "nagaram") and not is_anagram("rat", "car") and is_anagram("", "")
    groups = group_anagrams(["eat", "tea", "tan", "ate", "nat", "bat"])
    assert sorted(sorted(g) for g in groups) == [["ate", "eat", "tea"], ["bat"], ["nat", "tan"]]
    assert group_anagrams([""]) == [[""]]


def test_top_k():
    assert sorted(top_k_frequent([1, 1, 1, 2, 2, 3], 2)) == [1, 2]
    assert top_k_frequent([1], 1) == [1]
    rng = random.Random(9)
    for _ in range(1000):
        a = [rng.randint(0, 8) for _ in range(rng.randint(1, 30))]
        c = Counter(a)
        k = rng.randint(1, len(c))
        got = top_k_frequent(a, k)
        assert len(got) == k == len(set(got))
        # every chosen value is at least as frequent as every value left out
        assert min(c[v] for v in got) >= max([c[v] for v in c if v not in got] or [0])
