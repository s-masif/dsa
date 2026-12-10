"""LeetCode 312. Burst Balloons (Hard)
https://leetcode.com/problems/burst-balloons/

Explained in lesson 29.1: https://s-masif.github.io/dsa/dp/advanced-dp/
Generated from the handbook's tested code by tools/make_judge_ready.py. Paste the whole file into LeetCode.
"""


def burst_balloons(nums: list[int]) -> int:
    vals = [1] + nums + [1]
    n = len(vals)
    # best[i][j] = most coins from bursting every balloon strictly between i and j
    best = [[0] * n for _ in range(n)]
    for length in range(2, n):  # shorter intervals first
        for i in range(0, n - length):
            j = i + length
            for k in range(i + 1, j):  # k is the LAST balloon burst between i and j
                best[i][j] = max(best[i][j], best[i][k] + vals[i] * vals[k] * vals[j] + best[k][j])
    return best[0][n - 1]


class Solution:
    def maxCoins(self, nums):
        return burst_balloons(nums=nums)
