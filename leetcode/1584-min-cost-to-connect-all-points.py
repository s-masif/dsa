"""LeetCode 1584. Min Cost to Connect All Points (Medium)
https://leetcode.com/problems/min-cost-to-connect-all-points/

Explained in lesson 25.1: https://s-masif.github.io/dsa/graphs/minimum-spanning-trees/
Generated from the handbook's tested code by tools/make_judge_ready.py. Paste the whole file into LeetCode.
"""


def min_cost_connect_points(points: list[list[int]]) -> int:
    n = len(points)
    in_tree = [False] * n
    attach = [float("inf")] * n          # cheapest edge joining each point to the tree built so far
    attach[0] = 0
    total = 0
    for _ in range(n):                   # add one point per round: Prim without a heap, O(n^2)
        u = min((i for i in range(n) if not in_tree[i]), key=attach.__getitem__)
        in_tree[u] = True
        total += attach[u]
        ux, uy = points[u]
        for v in range(n):
            if not in_tree[v]:
                cost = abs(ux - points[v][0]) + abs(uy - points[v][1])
                if cost < attach[v]:
                    attach[v] = cost     # u offers v a cheaper connection
    return total


class Solution:
    def minCostConnectPoints(self, points):
        return min_cost_connect_points(points=points)
