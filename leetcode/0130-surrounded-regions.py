"""LeetCode 130. Surrounded Regions (Medium)
https://leetcode.com/problems/surrounded-regions/

Explained in lesson 21.2: https://s-masif.github.io/dsa/graphs/bfs-dfs/
Generated from the handbook's tested code by tools/make_judge_ready.py. Paste the whole file into LeetCode.
"""


STEPS = ((1, 0), (-1, 0), (0, 1), (0, -1))


def solve(board: list[list[str]]) -> None:
    rows, cols = len(board), len(board[0])
    stack = [(r, c) for r in range(rows) for c in range(cols)
             if (r in (0, rows - 1) or c in (0, cols - 1)) and board[r][c] == "O"]
    for r, c in stack:
        board[r][c] = "S"                            # safe: touches the border
    while stack:                                     # every "O" connected to a safe one is safe too
        r, c = stack.pop()
        for dr, dc in STEPS:
            nr, nc = r + dr, c + dc
            if 0 <= nr < rows and 0 <= nc < cols and board[nr][nc] == "O":
                board[nr][nc] = "S"
                stack.append((nr, nc))
    for r in range(rows):
        for c in range(cols):
            board[r][c] = "O" if board[r][c] == "S" else "X"   # the rest is surrounded: capture it


class Solution:
    def solve(self, board):
        return solve(board=board)
