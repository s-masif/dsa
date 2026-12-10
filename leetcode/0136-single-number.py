"""LeetCode 136. Single Number (Easy)
https://leetcode.com/problems/single-number/

Explained in lesson 30.1: https://s-masif.github.io/dsa/extended/bit-manipulation/
Generated from the handbook's tested code by tools/make_judge_ready.py. Paste the whole file into LeetCode.
"""


def single_number(nums: list[int]) -> int:
    result = 0
    for x in nums:
        result ^= x          # pairs cancel (a ^ a = 0), and order doesn't matter, so the single one is left
    return result


class Solution:
    def singleNumber(self, nums):
        return single_number(nums=nums)
