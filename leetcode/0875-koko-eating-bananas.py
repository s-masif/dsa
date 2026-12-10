"""LeetCode 875. Koko Eating Bananas (Medium)
https://leetcode.com/problems/koko-eating-bananas/

Explained in lesson 12.3: https://s-masif.github.io/dsa/core/binary-search-answer/
Generated from the handbook's tested code by tools/make_judge_ready.py. Paste the whole file into LeetCode.
"""


def first_true(lo: int, hi: int, ok) -> int:
    """Smallest x in [lo, hi] with ok(x) True, assuming ok is False...False True...True.

    Returns hi + 1 if ok is False everywhere.
    """
    hi += 1  # hi now means "none found"
    while lo < hi:
        mid = (lo + hi) // 2
        if ok(mid):
            hi = mid
        else:
            lo = mid + 1
    return lo


def min_eating_speed(piles: list[int], hours: int) -> int:
    """Smallest speed k so that eating piles (ceil(p / k) hours each) takes at most `hours`."""
    def can_finish(k: int) -> bool:
        return sum((p + k - 1) // k for p in piles) <= hours  # integer ceil(p / k)

    return first_true(1, max(piles), can_finish)  # speed max(piles) always works if hours >= len(piles)


def koko(piles: list[int], h: int) -> int:
    return min_eating_speed(piles, h)


class Solution:
    def minEatingSpeed(self, piles, h):
        return koko(piles=piles, h=h)
