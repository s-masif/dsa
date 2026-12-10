"""LeetCode 36. Valid Sudoku (Medium)
https://leetcode.com/problems/valid-sudoku/

Explained in lesson 5.1: https://s-masif.github.io/dsa/core/hash-maps/
Generated from the handbook's tested code by tools/make_judge_ready.py. Paste the whole file into LeetCode.
"""


def is_valid_sudoku(board: list[list[str]]) -> bool:
    seen = set()
    for r in range(9):
        for c in range(9):
            d = board[r][c]
            if d == ".":
                continue
            keys = (("row", r, d), ("col", c, d), ("box", r // 3, c // 3, d))
            if any(k in seen for k in keys):
                return False      # this digit already appeared in the same row, column or box
            seen.update(keys)
    return True


class Solution:
    def isValidSudoku(self, board):
        return is_valid_sudoku(board=board)
