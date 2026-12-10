"""LeetCode 746. Min Cost Climbing Stairs (Easy)
https://leetcode.com/problems/min-cost-climbing-stairs/

Explained in lesson 27.1: https://s-masif.github.io/dsa/dp/memoization/
Generated from the handbook's tested code by tools/make_judge_ready.py. Paste the whole file into LeetCode.
"""


from functools import lru_cache


def min_cost_climbing_stairs(cost: list[int]) -> int:
    n = len(cost)

    @lru_cache(maxsize=None)
    def fewest(i: int) -> int:
        """Least cost to get from step i to the top (just past the last step)."""
        if i >= n:
            return 0                                    # already at the top
        return cost[i] + min(fewest(i + 1), fewest(i + 2))   # pay for this step, then climb one or two

    return min(fewest(0), fewest(1))                    # you may start on step 0 or step 1


class Solution:
    def minCostClimbingStairs(self, cost):
        return min_cost_climbing_stairs(cost=cost)
