"""LeetCode 494. Target Sum (Medium)
https://leetcode.com/problems/target-sum/

Explained in lesson 28.2: https://s-masif.github.io/dsa/dp/knapsack/
Generated from the handbook's tested code by tools/make_judge_ready.py. Paste the whole file into LeetCode.
"""


def find_target_sum_ways(nums: list[int], target: int) -> int:
    # Let P be the numbers given "+". Then sum(P) - (total - sum(P)) = target, so sum(P) = (total + target) / 2.
    total = sum(nums)
    if abs(target) > total or (total + target) % 2:
        return 0
    goal = (total + target) // 2
    ways = [1] + [0] * goal                 # ways[s]: subsets (of the numbers seen so far) with sum s
    for x in nums:
        for s in range(goal, x - 1, -1):    # downwards: each number used at most once
            ways[s] += ways[s - x]
    return ways[goal]


class Solution:
    def findTargetSumWays(self, nums, target):
        return find_target_sum_ways(nums=nums, target=target)
