"""LeetCode 212. Word Search II (Hard)
https://leetcode.com/problems/word-search-ii/

Explained in lesson 20.1: https://s-masif.github.io/dsa/trees/tries/
Generated from the handbook's tested code by tools/make_judge_ready.py. Paste the whole file into LeetCode.
"""


def find_words(board: list[list[str]], words: list[str]) -> list[str]:
    root = {}
    for w in words:
        node = root
        for ch in w:
            node = node.setdefault(ch, {})
        node["$"] = w                         # store the whole word at its end node
    rows, cols, found = len(board), len(board[0]), []

    def walk(r: int, c: int, parent: dict) -> None:
        ch = board[r][c]
        node = parent[ch]
        if "$" in node:
            found.append(node.pop("$"))       # report each word once
        board[r][c] = "#"                     # mark the cell as used on this path
        for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            nr, nc = r + dr, c + dc
            if 0 <= nr < rows and 0 <= nc < cols and board[nr][nc] in node:
                walk(nr, nc, node)            # only continue along letters that start some word
        board[r][c] = ch                      # undo the mark
        if not node:
            parent.pop(ch)                    # prune: nothing left to find below this node

    for r in range(rows):
        for c in range(cols):
            if board[r][c] in root:
                walk(r, c, root)
    return found


class Solution:
    def findWords(self, board, words):
        return find_words(board=board, words=words)
