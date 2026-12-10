"""LeetCode 79. Word Search (Medium)
https://leetcode.com/problems/word-search/

Explained in lesson 16.2: https://s-masif.github.io/dsa/recursion/backtracking-permutations/
Generated from the handbook's tested code by tools/make_judge_ready.py. Paste the whole file into LeetCode.
"""


def word_exists(board: list[list[str]], word: str) -> bool:
    rows, cols = len(board), len(board[0])

    def match(r: int, c: int, i: int) -> bool:
        if i == len(word):
            return True
        if not (0 <= r < rows and 0 <= c < cols) or board[r][c] != word[i]:
            return False
        saved, board[r][c] = board[r][c], "#"  # mark as used on this path
        found = any(match(r + dr, c + dc, i + 1) for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)))
        board[r][c] = saved  # undo the mark
        return found

    return any(match(r, c, 0) for r in range(rows) for c in range(cols))


class Solution:
    def exist(self, board, word):
        return word_exists(board=board, word=word)
