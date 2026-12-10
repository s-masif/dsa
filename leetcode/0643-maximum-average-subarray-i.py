"""LeetCode 643. Maximum Average Subarray I (Easy)
https://leetcode.com/problems/maximum-average-subarray-i/

Explained in lesson 7.1: https://s-masif.github.io/dsa/core/sliding-window-fixed/
Generated from the handbook's tested code by tools/make_judge_ready.py. Paste the whole file into LeetCode.
"""


def find_max_average(nums: list[int], k: int) -> float:
    window = sum(nums[:k])
    best = window  # start from the first window, not 0: every sum may be negative
    for right in range(k, len(nums)):
        window += nums[right] - nums[right - k]
        best = max(best, window)
    return best / k  # divide once at the end; the largest sum gives the largest average


class Solution:
    def findMaxAverage(self, nums, k):
        return find_max_average(nums=nums, k=k)
