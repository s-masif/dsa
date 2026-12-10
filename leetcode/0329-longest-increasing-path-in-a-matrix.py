"""LeetCode 329. Longest Increasing Path in a Matrix (Hard)
https://leetcode.com/problems/longest-increasing-path-in-a-matrix/

Explained in lesson 29.1: https://s-masif.github.io/dsa/dp/advanced-dp/
Generated from the handbook's tested code by tools/make_judge_ready.py. Paste the whole file into LeetCode.
"""


from functools import lru_cache


def longest_increasing_path(matrix: list[list[int]]) -> int:
    rows, cols = len(matrix), len(matrix[0])

    @lru_cache(maxsize=None)
    def longest_from(r: int, c: int) -> int:
        """Length of the longest strictly increasing path that starts at (r, c)."""
        best = 1
        for nr, nc in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):
            if 0 <= nr < rows and 0 <= nc < cols and matrix[nr][nc] > matrix[r][c]:
                best = max(best, 1 + longest_from(nr, nc))   # values strictly increase, so no cycles
        return best

    return max(longest_from(r, c) for r in range(rows) for c in range(cols))


class Solution:
    def longestIncreasingPath(self, matrix):
        return longest_increasing_path(matrix=matrix)
