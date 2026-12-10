"""LeetCode 55. Jump Game (Medium)
https://leetcode.com/problems/jump-game/

Explained in lesson 26.1: https://s-masif.github.io/dsa/dp/greedy/
Generated from the handbook's tested code by tools/make_judge_ready.py. Paste the whole file into LeetCode.
"""


def can_reach_end(jumps: list[int]) -> bool:
    """jumps[i] = longest jump from i. Can we reach the last index from index 0?"""
    furthest = 0
    for i, j in enumerate(jumps):
        if i > furthest:
            return False  # i itself cannot be reached
        furthest = max(furthest, i + j)
    return True


def jump_game(nums: list[int]) -> bool:
    return can_reach_end(nums)


class Solution:
    def canJump(self, nums):
        return jump_game(nums=nums)
