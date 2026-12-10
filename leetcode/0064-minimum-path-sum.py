"""LeetCode 64. Minimum Path Sum (Medium)
https://leetcode.com/problems/minimum-path-sum/

Explained in lesson 28.1: https://s-masif.github.io/dsa/dp/dp-2d/
Generated from the handbook's tested code by tools/make_judge_ready.py. Paste the whole file into LeetCode.
"""


def min_path_sum(grid: list[list[int]]) -> int:
    rows, cols = len(grid), len(grid[0])
    best = [[0] * cols for _ in range(rows)]
    for r in range(rows):
        for c in range(cols):
            if r == 0 and c == 0:
                best[r][c] = grid[0][0]
            else:
                above = best[r - 1][c] if r > 0 else float("inf")
                left = best[r][c - 1] if c > 0 else float("inf")
                best[r][c] = grid[r][c] + min(above, left)    # arrive from the cheaper side
    return best[rows - 1][cols - 1]


class Solution:
    def minPathSum(self, grid):
        return min_path_sum(grid=grid)
