"""LeetCode 162. Find Peak Element (Medium)
https://leetcode.com/problems/find-peak-element/

Explained in lesson 12.2: https://s-masif.github.io/dsa/core/bounds/
Generated from the handbook's tested code by tools/make_judge_ready.py. Paste the whole file into LeetCode.
"""


def find_peak_element(nums: list[int]) -> int:
    lo, hi = 0, len(nums) - 1
    while lo < hi:
        mid = (lo + hi) // 2
        if nums[mid] < nums[mid + 1]:
            lo = mid + 1          # going uphill to the right: a peak lies to the right of mid
        else:
            hi = mid              # going downhill: mid itself or something to its left is a peak
    return lo


class Solution:
    def findPeakElement(self, nums):
        return find_peak_element(nums=nums)
