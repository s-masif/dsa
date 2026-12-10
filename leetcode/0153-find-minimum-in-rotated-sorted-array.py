"""LeetCode 153. Find Minimum in Rotated Sorted Array (Medium)
https://leetcode.com/problems/find-minimum-in-rotated-sorted-array/

Explained in lesson 12.3: https://s-masif.github.io/dsa/core/binary-search-answer/
Generated from the handbook's tested code by tools/make_judge_ready.py. Paste the whole file into LeetCode.
"""


def find_min_rotated(nums: list[int]) -> int:
    """Minimum of a sorted array of distinct values that has been rotated."""
    lo, hi = 0, len(nums) - 1
    while lo < hi:
        mid = (lo + hi) // 2
        if nums[mid] > nums[hi]:
            lo = mid + 1  # the drop (and the minimum) is right of mid
        else:
            hi = mid  # mid..hi is sorted; the minimum is at mid or left of it
    return nums[lo]


class Solution:
    def findMin(self, nums):
        return find_min_rotated(nums=nums)
