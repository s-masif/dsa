"""LeetCode 918. Maximum Sum Circular Subarray (Medium)
https://leetcode.com/problems/maximum-sum-circular-subarray/

Explained in lesson 9.1: https://s-masif.github.io/dsa/core/kadane/
Generated from the handbook's tested code by tools/make_judge_ready.py. Paste the whole file into LeetCode.
"""


def max_subarray_sum_circular(nums: list[int]) -> int:
    best_max = cur_max = nums[0]      # Kadane for the largest sum (a run that doesn't wrap)
    best_min = cur_min = nums[0]      # Kadane for the smallest sum
    for x in nums[1:]:
        cur_max = max(x, cur_max + x)
        best_max = max(best_max, cur_max)
        cur_min = min(x, cur_min + x)
        best_min = min(best_min, cur_min)
    total = sum(nums)
    if best_max < 0:
        return best_max               # every number is negative: wrapping would mean taking nothing
    return max(best_max, total - best_min)   # a wrapping run = everything except a middle run


class Solution:
    def maxSubarraySumCircular(self, nums):
        return max_subarray_sum_circular(nums=nums)
