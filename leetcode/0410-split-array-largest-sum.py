"""LeetCode 410. Split Array Largest Sum (Hard)
https://leetcode.com/problems/split-array-largest-sum/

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


def split_array(nums: list[int], k: int) -> int:
    # The answer is at least the largest item (it must sit in some part) and at most the total (one part).
    return first_true(max(nums), sum(nums), lambda limit: parts_needed(nums, limit) <= k)


class Solution:
    def splitArray(self, nums, k):
        return split_array(nums=nums, k=k)
