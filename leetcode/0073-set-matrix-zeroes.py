"""LeetCode 73. Set Matrix Zeroes (Medium)
https://leetcode.com/problems/set-matrix-zeroes/

Explained in lesson 4.1: https://s-masif.github.io/dsa/core/arrays/
Generated from the handbook's tested code by tools/make_judge_ready.py. Paste the whole file into LeetCode.
"""


def set_zeroes(matrix: list[list[int]]) -> None:
    rows, cols = len(matrix), len(matrix[0])
    zero_rows = {r for r in range(rows) for c in range(cols) if matrix[r][c] == 0}
    zero_cols = {c for r in range(rows) for c in range(cols) if matrix[r][c] == 0}
    for r in range(rows):                 # only now change anything, so new zeros can't spread
        for c in range(cols):
            if r in zero_rows or c in zero_cols:
                matrix[r][c] = 0


class Solution:
    def setZeroes(self, matrix):
        return set_zeroes(matrix=matrix)
