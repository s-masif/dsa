"""LeetCode 994. Rotting Oranges (Medium)
https://leetcode.com/problems/rotting-oranges/

Explained in lesson 21.2: https://s-masif.github.io/dsa/graphs/bfs-dfs/
Generated from the handbook's tested code by tools/make_judge_ready.py. Paste the whole file into LeetCode.
"""


from collections import deque


def minutes_to_rot(grid: list[list[int]]) -> int:
    """0 empty, 1 fresh, 2 rotten. Each minute rot spreads to adjacent fresh cells. -1 if some never rot."""
    rows, cols = len(grid), len(grid[0])
    queue = deque()
    fresh = 0
    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == 2:
                queue.append((r, c, 0))  # every source starts in the queue at time 0
            elif grid[r][c] == 1:
                fresh += 1
    grid = [row[:] for row in grid]  # do not modify the caller's grid
    minutes = 0
    while queue:
        r, c, t = queue.popleft()
        minutes = max(minutes, t)
        for nr, nc in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):
            if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] == 1:
                grid[nr][nc] = 2
                fresh -= 1
                queue.append((nr, nc, t + 1))
    return minutes if fresh == 0 else -1


class Solution:
    def orangesRotting(self, grid):
        return minutes_to_rot(grid=grid)
