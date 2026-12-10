"""LeetCode 74. Search a 2D Matrix (Medium)
https://leetcode.com/problems/search-a-2d-matrix/

Explained in lesson 12.1: https://s-masif.github.io/dsa/core/binary-search/
Generated from the handbook's tested code by tools/make_judge_ready.py. Paste the whole file into LeetCode.
"""


def search_matrix(matrix: list[list[int]], target: int) -> bool:
    rows, cols = len(matrix), len(matrix[0])
    lo, hi = 0, rows * cols - 1        # read the matrix row by row as one sorted list of rows * cols items
    while lo <= hi:
        mid = (lo + hi) // 2
        value = matrix[mid // cols][mid % cols]   # position mid -> (row, column)
        if value == target:
            return True
        if value < target:
            lo = mid + 1
        else:
            hi = mid - 1
    return False


class Solution:
    def searchMatrix(self, matrix, target):
        return search_matrix(matrix=matrix, target=target)
