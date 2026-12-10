"""LeetCode 152. Maximum Product Subarray (Medium)
https://leetcode.com/problems/maximum-product-subarray/

Explained in lesson 9.1: https://s-masif.github.io/dsa/core/kadane/
Generated from the handbook's tested code by tools/make_judge_ready.py. Paste the whole file into LeetCode.
"""


def max_product_subarray(nums: list[int]) -> int:
    """Largest product of a non-empty contiguous subarray."""
    hi = lo = best = nums[0]  # largest and smallest product ending at the current item
    for x in nums[1:]:
        candidates = (x, hi * x, lo * x)  # a negative x turns the smallest into the largest
        hi, lo = max(candidates), min(candidates)
        best = max(best, hi)
    return best


class Solution:
    def maxProduct(self, nums):
        return max_product_subarray(nums=nums)
