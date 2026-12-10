"""LeetCode 53. Maximum Subarray (Medium)
https://leetcode.com/problems/maximum-subarray/

Explained in lesson 9.1: https://s-masif.github.io/dsa/core/kadane/
Generated from the handbook's tested code by tools/make_judge_ready.py. Paste the whole file into LeetCode.
"""


def max_subarray(nums: list[int]) -> int:
    """Largest sum of a non-empty contiguous subarray."""
    best_ending_here = best = nums[0]
    for x in nums[1:]:
        # either extend the best subarray ending at the previous item, or start fresh at x
        best_ending_here = max(x, best_ending_here + x)
        best = max(best, best_ending_here)
    return best


class Solution:
    def maxSubArray(self, nums):
        return max_subarray(nums=nums)
