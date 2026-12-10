"""LeetCode 304. Range Sum Query 2D - Immutable (Medium)
https://leetcode.com/problems/range-sum-query-2d-immutable/

Explained in lesson 8.1: https://s-masif.github.io/dsa/core/prefix-sums/
Generated from the handbook's tested code by tools/make_judge_ready.py. Paste the whole file into LeetCode.
"""


def build_grid_prefix(grid: list[list[int]]) -> list[list[int]]:
    """P[r][c] = sum of grid[0:r][0:c]."""
    rows, cols = len(grid), len(grid[0]) if grid else 0
    P = [[0] * (cols + 1) for _ in range(rows + 1)]
    for r in range(rows):
        for c in range(cols):
            P[r + 1][c + 1] = grid[r][c] + P[r][c + 1] + P[r + 1][c] - P[r][c]
    return P


def grid_sum(P, r1: int, c1: int, r2: int, c2: int) -> int:
    """Sum of the rectangle with corners (r1, c1) and (r2, c2), inclusive."""
    return P[r2 + 1][c2 + 1] - P[r1][c2 + 1] - P[r2 + 1][c1] + P[r1][c1]


class NumMatrix:
    def __init__(self, matrix: list[list[int]]) -> None:
        self.P = build_grid_prefix(matrix)   # P[r][c] = sum of the rectangle above and left of (r, c)

    def sum_region(self, row1: int, col1: int, row2: int, col2: int) -> int:
        return grid_sum(self.P, row1, col1, row2, col2)


NumMatrix.sumRegion = NumMatrix.sum_region
