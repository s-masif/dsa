"""LeetCode 34. Find First and Last Position of Element in Sorted Array (Medium)
https://leetcode.com/problems/find-first-and-last-position-of-element-in-sorted-array/

Explained in lesson 12.2: https://s-masif.github.io/dsa/core/bounds/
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


def upper_bound(nums: list[int], target: int) -> int:
    """First index i with nums[i] > target. Same as bisect_right."""
    lo, hi = 0, len(nums)
    while lo < hi:
        mid = (lo + hi) // 2
        if nums[mid] <= target:
            lo = mid + 1
        else:
            hi = mid
    return lo


def search_range(nums: list[int], target: int) -> list[int]:
    first = lower_bound(nums, target)        # first position with value >= target
    if first == len(nums) or nums[first] != target:
        return [-1, -1]                      # target is absent
    last = upper_bound(nums, target) - 1     # first position with value > target, minus one
    return [first, last]


class Solution:
    def searchRange(self, nums, target):
        return search_range(nums=nums, target=target)
