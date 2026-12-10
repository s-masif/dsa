"""LeetCode 51. N-Queens (Hard)
https://leetcode.com/problems/n-queens/

Explained in lesson 16.2: https://s-masif.github.io/dsa/recursion/backtracking-permutations/
Generated from the handbook's tested code by tools/make_judge_ready.py. Paste the whole file into LeetCode.
"""


def solve_n_queens(n: int) -> list[list[str]]:
    boards, queen_col = [], []                  # queen_col[r] = column of the queen in row r
    cols, diag, anti = set(), set(), set()

    def place(row: int) -> None:
        if row == n:
            boards.append(["." * c + "Q" + "." * (n - c - 1) for c in queen_col])
            return
        for c in range(n):
            if c in cols or row - c in diag or row + c in anti:
                continue                        # attacked: prune
            cols.add(c)
            diag.add(row - c)
            anti.add(row + c)
            queen_col.append(c)
            place(row + 1)
            queen_col.pop()                     # undo everything we marked
            cols.remove(c)
            diag.remove(row - c)
            anti.remove(row + c)

    place(0)
    return boards


class Solution:
    def solveNQueens(self, n):
        return solve_n_queens(n=n)
