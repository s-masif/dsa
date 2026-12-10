"""LeetCode 268. Missing Number (Easy)
https://leetcode.com/problems/missing-number/

Explained in lesson 30.1: https://s-masif.github.io/dsa/extended/bit-manipulation/
Generated from the handbook's tested code by tools/make_judge_ready.py. Paste the whole file into LeetCode.
"""


def missing_number(nums: list[int]) -> int:
    """nums holds n distinct values from 0..n with one missing."""
    x = len(nums)
    for i, v in enumerate(nums):
        x ^= i ^ v  # every present value cancels with its index
    return x


class Solution:
    def missingNumber(self, nums):
        return missing_number(nums=nums)
