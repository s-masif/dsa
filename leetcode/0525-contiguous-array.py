"""LeetCode 525. Contiguous Array (Medium)
https://leetcode.com/problems/contiguous-array/

Explained in lesson 8.2: https://s-masif.github.io/dsa/core/prefix-sums-hash-map/
Generated from the handbook's tested code by tools/make_judge_ready.py. Paste the whole file into LeetCode.
"""


def find_max_length(nums: list[int]) -> int:
    first_seen = {0: -1}          # running sum -> earliest index where it appeared (-1: before the start)
    total = best = 0
    for i, x in enumerate(nums):
        total += 1 if x == 1 else -1   # recode 0 as -1: equal counts <=> the range sums to 0
        if total in first_seen:
            best = max(best, i - first_seen[total])
        else:
            first_seen[total] = i      # keep the earliest index only; it gives the longest range
    return best


class Solution:
    def findMaxLength(self, nums):
        return find_max_length(nums=nums)
