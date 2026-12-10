"""LeetCode 48. Rotate Image (Medium)
https://leetcode.com/problems/rotate-image/

Explained in lesson 4.1: https://s-masif.github.io/dsa/core/arrays/
Generated from the handbook's tested code by tools/make_judge_ready.py. Paste the whole file into LeetCode.
"""


def rotate_image(matrix: list[list[int]]) -> None:
    n = len(matrix)
    for r in range(n):                 # 1. transpose: swap across the main diagonal
        for c in range(r + 1, n):
            matrix[r][c], matrix[c][r] = matrix[c][r], matrix[r][c]
    for row in matrix:                 # 2. reverse each row
        row.reverse()


class Solution:
    def rotate(self, matrix):
        return rotate_image(matrix=matrix)
