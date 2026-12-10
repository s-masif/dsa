"""LeetCode 90. Subsets II (Medium)
https://leetcode.com/problems/subsets-ii/

Explained in lesson 16.2: https://s-masif.github.io/dsa/recursion/backtracking-permutations/
Generated from the handbook's tested code by tools/make_judge_ready.py. Paste the whole file into LeetCode.
"""


def subsets(nums: list[int]) -> list[list[int]]:
    result, path = [], []

    def choose(i: int) -> None:
        if i == len(nums):  # a decision has been made for every item
            result.append(path[:])  # save a copy (lesson 1.1)
            return
        choose(i + 1)  # choice 1: leave nums[i] out
        path.append(nums[i])  # choice 2: take nums[i] ...
        choose(i + 1)
        path.pop()  # ... and undo it before returning

    choose(0)
    return result


def subsets_with_duplicates(nums: list[int]) -> list[list[int]]:
    """All distinct subsets when nums may contain repeated values."""
    nums = sorted(nums)  # equal values become neighbours
    result, path = [], []

    def choose(start: int) -> None:
        result.append(path[:])  # every node of the tree is a subset
        for i in range(start, len(nums)):
            if i > start and nums[i] == nums[i - 1]:
                continue  # same value as the previous option at this level: same subtree
            path.append(nums[i])
            choose(i + 1)
            path.pop()

    choose(0)
    return result


class Solution:
    def subsetsWithDup(self, nums):
        return subsets_with_duplicates(nums=nums)
