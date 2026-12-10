"""LeetCode 131. Palindrome Partitioning (Medium)
https://leetcode.com/problems/palindrome-partitioning/

Explained in lesson 16.2: https://s-masif.github.io/dsa/recursion/backtracking-permutations/
Generated from the handbook's tested code by tools/make_judge_ready.py. Paste the whole file into LeetCode.
"""


def partition(s: str) -> list[list[str]]:
    out, path = [], []

    def choose(start: int) -> None:
        if start == len(s):
            out.append(path[:])
            return
        for end in range(start + 1, len(s) + 1):    # the next piece is s[start:end]
            piece = s[start:end]
            if piece == piece[::-1]:                 # only palindromic pieces may be chosen
                path.append(piece)
                choose(end)
                path.pop()

    choose(0)
    return out


class Solution:
    def partition(self, s):
        return partition(s=s)
