"""LeetCode 70. Climbing Stairs (Easy)
https://leetcode.com/problems/climbing-stairs/

Explained in lesson 14.2: https://s-masif.github.io/dsa/recursion/recursion-trees/
Generated from the handbook's tested code by tools/make_judge_ready.py. Paste the whole file into LeetCode.
"""


from functools import lru_cache


def climb_stairs(n: int) -> int:
    @lru_cache(maxsize=None)
    def ways(k: int) -> int:
        if k <= 1:
            return 1                       # 0 stairs: one way (do nothing); 1 stair: one step
        return ways(k - 1) + ways(k - 2)   # the last move was a 1-step or a 2-step
    return ways(n)


class Solution:
    def climbStairs(self, n):
        return climb_stairs(n=n)
