"""LeetCode 54. Spiral Matrix (Medium)
https://leetcode.com/problems/spiral-matrix/

Explained in lesson 4.1: https://s-masif.github.io/dsa/core/arrays/
Generated from the handbook's tested code by tools/make_judge_ready.py. Paste the whole file into LeetCode.
"""


def spiral_order(matrix: list[list[int]]) -> list[int]:
    top, bottom = 0, len(matrix) - 1
    left, right = 0, len(matrix[0]) - 1
    out = []
    while top <= bottom and left <= right:
        for c in range(left, right + 1):          # along the top row, left to right
            out.append(matrix[top][c])
        top += 1
        for r in range(top, bottom + 1):          # down the right column
            out.append(matrix[r][right])
        right -= 1
        if top <= bottom:                         # a bottom row is left only if rows remain
            for c in range(right, left - 1, -1):  # along the bottom row, right to left
                out.append(matrix[bottom][c])
            bottom -= 1
        if left <= right:                         # a left column is left only if columns remain
            for r in range(bottom, top - 1, -1):  # up the left column
                out.append(matrix[r][left])
            left += 1
    return out


class Solution:
    def spiralOrder(self, matrix):
        return spiral_order(matrix=matrix)
