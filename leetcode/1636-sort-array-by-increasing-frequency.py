"""LeetCode 1636. Sort Array by Increasing Frequency (Easy)
https://leetcode.com/problems/sort-array-by-increasing-frequency/

Explained in lesson 13.1: https://s-masif.github.io/dsa/core/sorting-as-a-tool/
Generated from the handbook's tested code by tools/make_judge_ready.py. Paste the whole file into LeetCode.
"""


from collections import Counter


def frequency_sort(nums: list[int]) -> list[int]:
    count = Counter(nums)
    # rarer values first; among equally common values, the larger value first
    return sorted(nums, key=lambda v: (count[v], -v))


class Solution:
    def frequencySort(self, nums):
        return frequency_sort(nums=nums)
