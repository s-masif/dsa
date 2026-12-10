"""LeetCode 198. House Robber (Medium)
https://leetcode.com/problems/house-robber/

Explained in lesson 27.1: https://s-masif.github.io/dsa/dp/memoization/
Generated from the handbook's tested code by tools/make_judge_ready.py. Paste the whole file into LeetCode.
"""


from functools import lru_cache


def rob_memo(houses: list[int]) -> int:
    @lru_cache(maxsize=None)
    def best(i: int) -> int:
        if i >= len(houses):
            return 0
        return max(best(i + 1), houses[i] + best(i + 2))
    return best(0)


def house_robber(nums: list[int]) -> int:
    return rob_memo(nums)


class Solution:
    def rob(self, nums):
        return house_robber(nums=nums)
