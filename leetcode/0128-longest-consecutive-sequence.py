"""LeetCode 128. Longest Consecutive Sequence (Medium)
https://leetcode.com/problems/longest-consecutive-sequence/

Explained in lesson 5.1: https://s-masif.github.io/dsa/core/hash-maps/
Generated from the handbook's tested code by tools/make_judge_ready.py. Paste the whole file into LeetCode.
"""


def longest_consecutive(nums: list[int]) -> int:
    present = set(nums)
    best = 0
    for x in present:
        if x - 1 in present:
            continue              # x is not the start of a run; the run's start will count it
        length = 1
        while x + length in present:
            length += 1
        best = max(best, length)
    return best


class Solution:
    def longestConsecutive(self, nums):
        return longest_consecutive(nums=nums)
