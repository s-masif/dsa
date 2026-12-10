"""LeetCode 724. Find Pivot Index (Easy)
https://leetcode.com/problems/find-pivot-index/

Explained in lesson 8.1: https://s-masif.github.io/dsa/core/prefix-sums/
Generated from the handbook's tested code by tools/make_judge_ready.py. Paste the whole file into LeetCode.
"""


def pivot_index(nums: list[int]) -> int:
    total = sum(nums)
    left = 0                      # sum of everything before i
    for i, x in enumerate(nums):
        right = total - left - x  # sum of everything after i
        if left == right:
            return i              # the leftmost pivot, because we go left to right
        left += x
    return -1


class Solution:
    def pivotIndex(self, nums):
        return pivot_index(nums=nums)
