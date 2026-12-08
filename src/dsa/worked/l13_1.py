"""Lesson 13.1 worked problems: sorting as a tool, custom keys."""
from collections import Counter
from itertools import combinations

from dsa.worked import lc


# --8<-- [start:lc1200]
def minimum_abs_difference(arr: list[int]) -> list[list[int]]:
    s = sorted(arr)
    best = min(b - a for a, b in zip(s, s[1:]))         # the closest pair is always a pair of neighbours
    return [[a, b] for a, b in zip(s, s[1:]) if b - a == best]   # already in ascending order
# --8<-- [end:lc1200]


def _min_diff_brute(arr):
    pairs = [sorted(p) for p in combinations(arr, 2)]
    best = min(b - a for a, b in pairs)
    return sorted(p for p in pairs if p[1] - p[0] == best)


lc(1200, brute=_min_diff_brute,
   gen=lambda rng: {"arr": rng.sample(range(-30, 31), rng.randint(2, 9))})(minimum_abs_difference)


# --8<-- [start:lc1636]
def frequency_sort(nums: list[int]) -> list[int]:
    count = Counter(nums)
    # rarer values first; among equally common values, the larger value first
    return sorted(nums, key=lambda v: (count[v], -v))
# --8<-- [end:lc1636]


def _freq_brute(nums):
    out = []
    for v in sorted(set(nums), key=lambda v: (nums.count(v), -v)):
        out += [v] * nums.count(v)
    return out


lc(1636, brute=_freq_brute,
   gen=lambda rng: {"nums": [rng.randint(-5, 5) for _ in range(rng.randint(1, 12))]})(frequency_sort)


# --8<-- [start:lc451]
def frequency_sort_chars(s: str) -> str:
    count = Counter(s)
    order = sorted(count, key=lambda ch: -count[ch])     # distinct characters, most common first
    return "".join(ch * count[ch] for ch in order)       # each character's copies stay together
# --8<-- [end:lc451]


def _valid_char_order(answer, s):
    if sorted(answer) != sorted(s):
        return False
    count = Counter(s)
    runs = [answer[0]] if answer else []
    for a, b in zip(answer, answer[1:]):
        if a != b:
            runs.append(b)
    return len(runs) == len(count) and all(count[x] >= count[y] for x, y in zip(runs, runs[1:]))


lc(451, compare="valid", brute=_valid_char_order,
   gen=lambda rng: {"s": "".join(rng.choice("aAbc1") for _ in range(rng.randint(1, 12)))})(frequency_sort_chars)
