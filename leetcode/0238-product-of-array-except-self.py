"""LeetCode 238. Product of Array Except Self (Medium)
https://leetcode.com/problems/product-of-array-except-self/

Explained in lesson 8.1: https://s-masif.github.io/dsa/core/prefix-sums/
Generated from the handbook's tested code by tools/make_judge_ready.py. Paste the whole file into LeetCode.
"""


def product_except_self(nums: list[int]) -> list[int]:
    """answer[i] = product of every item except nums[i], without division."""
    n = len(nums)
    answer = [1] * n
    left = 1  # product of nums[0:i]
    for i in range(n):
        answer[i] = left
        left *= nums[i]
    right = 1  # product of nums[i+1:]
    for i in range(n - 1, -1, -1):
        answer[i] *= right
        right *= nums[i]
    return answer


class Solution:
    def productExceptSelf(self, nums):
        return product_except_self(nums=nums)
