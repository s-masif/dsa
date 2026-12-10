"""LeetCode 464. Can I Win (Medium)
https://leetcode.com/problems/can-i-win/

Explained in lesson 29.2: https://s-masif.github.io/dsa/dp/game-theory/
Generated from the handbook's tested code by tools/make_judge_ready.py. Paste the whole file into LeetCode.
"""


from functools import cache


def can_i_win(maxChoosableInteger: int, desiredTotal: int) -> bool:  # noqa: N803 (LeetCode's names)
    n, desired_total = maxChoosableInteger, desiredTotal
    if n * (n + 1) // 2 < desired_total:
        return False                       # even using every number, nobody can reach the total

    @cache
    def wins(used: int, total: int) -> bool:   # can the player to move force a win? bit k of `used` = k taken
        for k in range(1, n + 1):
            if not used >> k & 1:
                if total + k >= desired_total or not wins(used | 1 << k, total + k):
                    return True            # reach the target now, or leave the opponent a losing position
        return False
    return wins(0, 0)


class Solution:
    def canIWin(self, maxChoosableInteger, desiredTotal):
        return can_i_win(maxChoosableInteger=maxChoosableInteger, desiredTotal=desiredTotal)
