"""LeetCode 213. House Robber II (Medium)
https://leetcode.com/problems/house-robber-ii/

Explained in lesson 27.2: https://s-masif.github.io/dsa/dp/tabulation/
Generated from the handbook's tested code by tools/make_judge_ready.py. Paste the whole file into LeetCode.
"""


def rob(houses: list[int]) -> int:
    next1 = next2 = 0  # best[i + 1] and best[i + 2]
    for money in reversed(houses):
        next1, next2 = max(next1, money + next2), next1
    return next1


def rob_circle(nums: list[int]) -> int:
    if len(nums) == 1:
        return nums[0]
    # The first and last houses are neighbours, so at most one of them is robbed:
    # either leave out the last house, or leave out the first, and solve each as a straight row.
    return max(rob(nums[:-1]), rob(nums[1:]))


class Solution:
    def rob(self, nums):
        return rob_circle(nums=nums)
