"""LeetCode 1368. Minimum Cost to Make at Least One Valid Path in a Grid (Hard)
https://leetcode.com/problems/minimum-cost-to-make-at-least-one-valid-path-in-a-grid/

Explained in lesson 24.2: https://s-masif.github.io/dsa/graphs/zero-one-bfs/
Generated from the handbook's tested code by tools/make_judge_ready.py. Paste the whole file into LeetCode.
"""


from collections import deque


ARROWS = {1: (0, 1), 2: (0, -1), 3: (1, 0), 4: (-1, 0)}


def min_cost(grid: list[list[int]]) -> int:
    rows, cols = len(grid), len(grid[0])
    dist = [[float("inf")] * cols for _ in range(rows)]
    dist[0][0] = 0
    dq = deque([(0, 0)])
    while dq:
        r, c = dq.popleft()
        for arrow, (dr, dc) in ARROWS.items():
            nr, nc = r + dr, c + dc
            if 0 <= nr < rows and 0 <= nc < cols:
                w = 0 if grid[r][c] == arrow else 1  # following the sign is free; changing it costs 1
                if dist[r][c] + w < dist[nr][nc]:
                    dist[nr][nc] = dist[r][c] + w
                    (dq.appendleft if w == 0 else dq.append)((nr, nc))
    return dist[rows - 1][cols - 1]


class Solution:
    def minCost(self, grid):
        return min_cost(grid=grid)
