"""LeetCode 62. Unique Paths (Medium)
https://leetcode.com/problems/unique-paths/

Explained in lesson 28.1: https://s-masif.github.io/dsa/dp/dp-2d/
Generated from the handbook's tested code by tools/make_judge_ready.py. Paste the whole file into LeetCode.
"""


def unique_paths(m: int, n: int) -> int:
    row = [1] * n                      # the top row: one way to reach each cell, moving right only
    for _ in range(1, m):
        for c in range(1, n):
            row[c] += row[c - 1]       # from above (old row[c]) plus from the left (new row[c - 1])
    return row[n - 1]


class Solution:
    def uniquePaths(self, m, n):
        return unique_paths(m=m, n=n)
