"""LeetCode 137. Single Number II (Medium)
https://leetcode.com/problems/single-number-ii/

Explained in lesson 30.1: https://s-masif.github.io/dsa/extended/bit-manipulation/
Generated from the handbook's tested code by tools/make_judge_ready.py. Paste the whole file into LeetCode.
"""


def single_number_ii(nums: list[int]) -> int:
    result = 0
    for bit in range(32):
        total = sum((x >> bit) & 1 for x in nums)   # how many numbers have this bit set
        if total % 3:                               # the triples contribute a multiple of 3
            result |= 1 << bit
    return result - (1 << 32) if result >= 1 << 31 else result   # read bit 31 as the sign, as a 32-bit int would


class Solution:
    def singleNumber(self, nums):
        return single_number_ii(nums=nums)
