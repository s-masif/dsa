import random
from collections import Counter

from dsa.u07_sliding_window import (longest_unique_substring, longest_unique_substring_shrink,
                                    longest_with_k_replacements, longest_with_k_replacements_fast, max_window_sum, max_window_sum_brute, min_subarray_len,
                                    min_window, trace_fixed, trace_longest_unique)

rng = random.Random(11)


def test_fixed_window():
    assert max_window_sum([2, 1, 5, 1, 3, 2], 3) == 9
    assert max_window_sum([-1, -2, -3], 1) == -1
    for _ in range(3000):
        a = [rng.randint(-10, 10) for _ in range(rng.randint(1, 15))]
        k = rng.randint(1, len(a))
        assert max_window_sum(a, k) == max_window_sum_brute(a, k)


def brute_unique(s):
    return max([j - i for i in range(len(s)) for j in range(i, len(s) + 1) if len(set(s[i:j])) == j - i] or [0])


def test_longest_unique():
    for f in (longest_unique_substring, longest_unique_substring_shrink):
        assert f("abcabcbb") == 3 and f("bbbbb") == 1 and f("pwwkew") == 3 and f("") == 0 and f("abba") == 2
    for _ in range(2000):
        s = "".join(rng.choice("abcd") for _ in range(rng.randint(0, 12)))
        assert longest_unique_substring(s) == longest_unique_substring_shrink(s) == brute_unique(s)


def test_min_subarray_len():
    assert min_subarray_len(7, [2, 3, 1, 2, 4, 3]) == 2
    assert min_subarray_len(11, [1, 1, 1]) == 0
    for _ in range(2000):
        a = [rng.randint(1, 9) for _ in range(rng.randint(0, 12))]
        t = rng.randint(1, 40)
        ref = min([j - i for i in range(len(a)) for j in range(i + 1, len(a) + 1) if sum(a[i:j]) >= t] or [0])
        assert min_subarray_len(t, a) == ref


def test_replacement():
    assert longest_with_k_replacements("ABAB", 2) == 4
    assert longest_with_k_replacements("AABABBA", 1) == 4
    for _ in range(1500):
        s = "".join(rng.choice("ABC") for _ in range(rng.randint(0, 10)))
        k = rng.randint(0, 3)
        ref = max([j - i for i in range(len(s)) for j in range(i + 1, len(s) + 1)
                   if (j - i) - max(Counter(s[i:j]).values()) <= k] or [0])
        assert longest_with_k_replacements(s, k) == longest_with_k_replacements_fast(s, k) == ref


def test_min_window():
    assert min_window("ADOBECODEBANC", "ABC") == "BANC"
    assert min_window("a", "a") == "a" and min_window("a", "aa") == ""
    for _ in range(1500):
        s = "".join(rng.choice("abc") for _ in range(rng.randint(0, 10)))
        t = "".join(rng.choice("abc") for _ in range(rng.randint(1, 3)))
        need = Counter(t)
        cands = [s[i:j] for i in range(len(s)) for j in range(i + 1, len(s) + 1)
                 if not need - Counter(s[i:j])]
        got = min_window(s, t)
        if not cands:
            assert got == ""
        else:
            assert len(got) == min(map(len, cands)) and not need - Counter(got) and got in s


def test_traces():
    t = trace_fixed([2, 1, 5, 1, 3, 2, 7, 1], 3)
    assert t["steps"][-1]["vars"]["best"] == max_window_sum([2, 1, 5, 1, 3, 2, 7, 1], 3)
    u = trace_longest_unique("abcabcbb")
    assert u["steps"][-1]["vars"]["best"] == 3
