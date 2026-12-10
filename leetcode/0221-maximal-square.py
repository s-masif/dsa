"""LeetCode 221. Maximal Square (Medium)
https://leetcode.com/problems/maximal-square/

Explained in lesson 36.5: https://s-masif.github.io/dsa/interview/more-mocks/
Generated from the handbook's tested code by tools/make_judge_ready.py. Paste the whole file into LeetCode.
"""


def maximal_square(matrix: list[list[str]]) -> int:
    rows, cols = len(matrix), len(matrix[0])
    side = [[0] * (cols + 1) for _ in range(rows + 1)]   # side[r+1][c+1]: largest all-'1' square ending at (r, c)
    best = 0
    for r in range(rows):
        for c in range(cols):
            if matrix[r][c] == "1":
                # limited by the squares ending above, to the left, and diagonally up-left
                side[r + 1][c + 1] = 1 + min(side[r][c + 1], side[r + 1][c], side[r][c])
                best = max(best, side[r + 1][c + 1])
    return best * best


class Solution:
    def maximalSquare(self, matrix):
        return maximal_square(matrix=matrix)
