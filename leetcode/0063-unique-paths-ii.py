"""LeetCode 63. Unique Paths II (Medium)
https://leetcode.com/problems/unique-paths-ii/

Explained in lesson 28.1: https://s-masif.github.io/dsa/dp/dp-2d/
Generated from the handbook's tested code by tools/make_judge_ready.py. Paste the whole file into LeetCode.
"""


def grid_paths(blocked: list[list[int]]) -> int:
    """Paths from top-left to bottom-right moving right or down; 1 marks a blocked cell."""
    rows, cols = len(blocked), len(blocked[0])
    paths = [[0] * cols for _ in range(rows)]
    for r in range(rows):
        for c in range(cols):
            if blocked[r][c]:
                continue
            if r == 0 and c == 0:
                paths[r][c] = 1
            else:
                from_above = paths[r - 1][c] if r > 0 else 0
                from_left = paths[r][c - 1] if c > 0 else 0
                paths[r][c] = from_above + from_left
    return paths[rows - 1][cols - 1]


def unique_paths_with_obstacles(obstacleGrid: list[list[int]]) -> int:  # noqa: N803
    return grid_paths(obstacleGrid)


class Solution:
    def uniquePathsWithObstacles(self, obstacleGrid):
        return unique_paths_with_obstacles(obstacleGrid=obstacleGrid)
