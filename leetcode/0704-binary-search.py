"""LeetCode 704. Binary Search (Easy)
https://leetcode.com/problems/binary-search/

Explained in lesson 12.1: https://s-masif.github.io/dsa/core/binary-search/
Generated from the handbook's tested code by tools/make_judge_ready.py. Paste the whole file into LeetCode.
"""


def binary_search(nums: list[int], target: int) -> int:
    """Index of target in sorted nums, or -1."""
    lo, hi = 0, len(nums) - 1  # target, if present, is within nums[lo..hi]
    while lo <= hi:
        mid = (lo + hi) // 2
        if nums[mid] == target:
            return mid
        if nums[mid] < target:
            lo = mid + 1  # everything up to mid is too small
        else:
            hi = mid - 1  # everything from mid on is too large
    return -1


class Solution:
    def search(self, nums, target):
        return binary_search(nums=nums, target=target)
