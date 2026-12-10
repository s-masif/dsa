"""LeetCode 78. Subsets (Medium)
https://leetcode.com/problems/subsets/

Explained in lesson 16.1: https://s-masif.github.io/dsa/recursion/backtracking-subsets/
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


class Solution:
    def subsets(self, nums):
        return subsets(nums=nums)
