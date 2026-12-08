"""Lesson 7.2 worked problems: variable-size sliding window."""
from collections import Counter

from dsa.u07_sliding_window import longest_with_k_replacements, min_window
from dsa.worked import lc


def _ones_brute(nums, k):
    best = 0
    for i in range(len(nums)):
        for j in range(i, len(nums)):
            if nums[i:j + 1].count(0) <= k:
                best = max(best, j - i + 1)
    return best


# --8<-- [start:lc1004]
def longest_ones(nums: list[int], k: int) -> int:
    left = zeros = best = 0
    for right, x in enumerate(nums):
        if x == 0:
            zeros += 1
        while zeros > k:          # too many zeros to flip: shrink from the left
            if nums[left] == 0:
                zeros -= 1
            left += 1
        best = max(best, right - left + 1)
    return best
# --8<-- [end:lc1004]


lc(1004, brute=_ones_brute,
   gen=lambda rng: {"nums": [rng.randint(0, 1) for _ in range(rng.randint(1, 14))],
                    "k": rng.randint(0, 4)})(longest_ones)


def _replacement_brute(s, k):
    best = 0
    for i in range(len(s)):
        for j in range(i, len(s)):
            block = s[i:j + 1]
            if len(block) - max(Counter(block).values()) <= k:
                best = max(best, len(block))
    return best


lc(424, brute=_replacement_brute,
   gen=lambda rng: {"s": "".join(rng.choice("ABC") for _ in range(rng.randint(1, 12))),
                    "k": rng.randint(0, 3)})(longest_with_k_replacements)


def _min_window_brute(s, t):
    need = Counter(t)
    for length in range(len(t), len(s) + 1):
        for i in range(len(s) - length + 1):
            if not need - Counter(s[i:i + length]):
                return s[i:i + length]
    return ""


lc(76, brute=_min_window_brute,
   gen=lambda rng: {"s": "".join(rng.choice("abc") for _ in range(rng.randint(1, 10))),
                    "t": "".join(rng.choice("abc") for _ in range(rng.randint(1, 3)))})(min_window)
