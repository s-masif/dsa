"""LeetCode 416. Partition Equal Subset Sum (Medium)
https://leetcode.com/problems/partition-equal-subset-sum/

Explained in lesson 28.2: https://s-masif.github.io/dsa/dp/knapsack/
Generated from the handbook's tested code by tools/make_judge_ready.py. Paste the whole file into LeetCode.
"""


def can_partition(nums: list[int]) -> bool:
    """Can nums be split into two groups with equal sums?"""
    total = sum(nums)
    if total % 2:
        return False
    target = total // 2
    reachable = [True] + [False] * target  # reachable[s]: some subset sums to s
    for x in nums:
        for s in range(target, x - 1, -1):  # each number used at most once
            reachable[s] = reachable[s] or reachable[s - x]
    return reachable[target]


class Solution:
    def canPartition(self, nums):
        return can_partition(nums=nums)
