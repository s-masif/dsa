"""LeetCode 1011. Capacity To Ship Packages Within D Days (Medium)
https://leetcode.com/problems/capacity-to-ship-packages-within-d-days/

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


def parts_needed(items: list[int], limit: int) -> int:
    """Fewest consecutive groups with every group's sum <= limit (limit >= max(items)). Greedy: fill each group."""
    groups, current = 1, 0
    for x in items:
        if current + x > limit:
            groups += 1           # x doesn't fit: start a new group with it
            current = 0
        current += x
    return groups


def ship_within_days(weights: list[int], days: int) -> int:
    # Capacity max(weights) is the least that can carry every package; sum(weights) ships all in one day.
    return first_true(max(weights), sum(weights), lambda cap: parts_needed(weights, cap) <= days)


class Solution:
    def shipWithinDays(self, weights, days):
        return ship_within_days(weights=weights, days=days)
