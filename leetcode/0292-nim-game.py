"""LeetCode 292. Nim Game (Easy)
https://leetcode.com/problems/nim-game/

Explained in lesson 29.2: https://s-masif.github.io/dsa/dp/game-theory/
Generated from the handbook's tested code by tools/make_judge_ready.py. Paste the whole file into LeetCode.
"""


def can_win_nim(n: int) -> bool:
    # Positions 4, 8, 12, ... are losing for the player to move: whatever you take (1-3),
    # the opponent takes 4 minus that and hands you the next multiple of 4.
    return n % 4 != 0


class Solution:
    def canWinNim(self, n):
        return can_win_nim(n=n)
