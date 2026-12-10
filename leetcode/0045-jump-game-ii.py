"""LeetCode 45. Jump Game II (Medium)
https://leetcode.com/problems/jump-game-ii/

Explained in lesson 26.1: https://s-masif.github.io/dsa/dp/greedy/
Generated from the handbook's tested code by tools/make_judge_ready.py. Paste the whole file into LeetCode.
"""


def min_jumps(jumps: list[int]) -> int:
    """Fewest jumps to reach the last index (assumed reachable)."""
    count, current_end, furthest = 0, 0, 0
    for i in range(len(jumps) - 1):
        furthest = max(furthest, i + jumps[i])
        if i == current_end:  # must jump now; jump to the best place found in this range
            count += 1
            current_end = furthest
    return count


def jump_game_ii(nums: list[int]) -> int:
    return min_jumps(nums)


class Solution:
    def jump(self, nums):
        return jump_game_ii(nums=nums)
