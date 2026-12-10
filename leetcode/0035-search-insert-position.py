"""LeetCode 35. Search Insert Position (Easy)
https://leetcode.com/problems/search-insert-position/

Explained in lesson 12.1: https://s-masif.github.io/dsa/core/binary-search/
Generated from the handbook's tested code by tools/make_judge_ready.py. Paste the whole file into LeetCode.
"""


def lower_bound(nums: list[int], target: int) -> int:
    """First index i with nums[i] >= target (len(nums) if none). Same as bisect_left."""
    lo, hi = 0, len(nums)  # answer is in [lo, hi]; hi = len(nums) means "none"
    while lo < hi:
        mid = (lo + hi) // 2
        if nums[mid] < target:
            lo = mid + 1  # mid is too small, so the answer is after it
        else:
            hi = mid  # mid could be the answer; keep it
    return lo


def search_insert(nums: list[int], target: int) -> int:
    return lower_bound(nums, target)  # the first position whose value is >= target


class Solution:
    def searchInsert(self, nums, target):
        return search_insert(nums=nums, target=target)
