"""LeetCode 442. Find All Duplicates in an Array (Medium)
https://leetcode.com/problems/find-all-duplicates-in-an-array/

Explained in lesson 6.3: https://s-masif.github.io/dsa/core/cyclic-sort/
Generated from the handbook's tested code by tools/make_judge_ready.py. Paste the whole file into LeetCode.
"""


def find_duplicates(nums: list[int]) -> list[int]:
    twice = []
    for x in nums:
        seat = abs(x) - 1          # the value may already carry a minus sign from an earlier mark
        if nums[seat] < 0:
            twice.append(abs(x))   # someone already flipped this seat: x has been seen before
        else:
            nums[seat] = -nums[seat]
    return twice


class Solution:
    def findDuplicates(self, nums):
        return find_duplicates(nums=nums)
