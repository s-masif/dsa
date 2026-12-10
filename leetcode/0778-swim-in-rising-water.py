"""LeetCode 778. Swim in Rising Water (Hard)
https://leetcode.com/problems/swim-in-rising-water/

Explained in lesson 24.1: https://s-masif.github.io/dsa/graphs/dijkstra/
Generated from the handbook's tested code by tools/make_judge_ready.py. Paste the whole file into LeetCode.
"""


import heapq


def swim_in_water(grid: list[list[int]]) -> int:
    n = len(grid)
    seen = {(0, 0)}
    heap = [(grid[0][0], 0, 0)]                       # (the highest cell on the route so far, row, column)
    while heap:
        t, r, c = heapq.heappop(heap)
        if (r, c) == (n - 1, n - 1):
            return t
        for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            nr, nc = r + dr, c + dc
            if 0 <= nr < n and 0 <= nc < n and (nr, nc) not in seen:
                seen.add((nr, nc))
                heapq.heappush(heap, (max(t, grid[nr][nc]), nr, nc))
    return -1


class Solution:
    def swimInWater(self, grid):
        return swim_in_water(grid=grid)
