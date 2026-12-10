"""LeetCode 1140. Stone Game II (Medium)
https://leetcode.com/problems/stone-game-ii/

Explained in lesson 29.2: https://s-masif.github.io/dsa/dp/game-theory/
Generated from the handbook's tested code by tools/make_judge_ready.py. Paste the whole file into LeetCode.
"""


from functools import cache


def stone_game_ii(piles: list[int]) -> int:
    n = len(piles)
    suffix = [0] * (n + 1)                 # suffix[i] = stones in piles[i:]
    for i in range(n - 1, -1, -1):
        suffix[i] = suffix[i + 1] + piles[i]

    @cache
    def best(i: int, m: int) -> int:       # the most stones the player to move can get from piles[i:]
        if i + 2 * m >= n:
            return suffix[i]               # allowed to take everything that's left, so do
        # whatever I don't get, the opponent does: minimise what they can collect after my move
        return suffix[i] - min(best(i + x, max(m, x)) for x in range(1, 2 * m + 1))
    return best(0, 1)


class Solution:
    def stoneGameII(self, piles):
        return stone_game_ii(piles=piles)
