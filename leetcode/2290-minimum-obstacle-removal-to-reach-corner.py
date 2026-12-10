"""LeetCode 2290. Minimum Obstacle Removal to Reach Corner (Hard)
https://leetcode.com/problems/minimum-obstacle-removal-to-reach-corner/

Explained in lesson 24.2: https://s-masif.github.io/dsa/graphs/zero-one-bfs/
Generated from the handbook's tested code by tools/make_judge_ready.py. Paste the whole file into LeetCode.
"""


from collections import deque


def minimum_obstacles(grid: list[list[int]]) -> int:
    rows, cols = len(grid), len(grid[0])
    dist = [[float("inf")] * cols for _ in range(rows)]
    dist[0][0] = 0
    dq = deque([(0, 0)])
    while dq:
        r, c = dq.popleft()
        for nr, nc in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):
            if 0 <= nr < rows and 0 <= nc < cols:
                w = grid[nr][nc]                     # stepping onto an obstacle costs 1 removal, an empty cell 0
                if dist[r][c] + w < dist[nr][nc]:
                    dist[nr][nc] = dist[r][c] + w
                    if w == 0:
                        dq.appendleft((nr, nc))      # same distance: front of the line
                    else:
                        dq.append((nr, nc))          # one more: back of the line
    return dist[rows - 1][cols - 1]


class Solution:
    def minimumObstacles(self, grid):
        return minimum_obstacles(grid=grid)
