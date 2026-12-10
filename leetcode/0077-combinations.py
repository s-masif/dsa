"""LeetCode 77. Combinations (Medium)
https://leetcode.com/problems/combinations/

Explained in lesson 16.1: https://s-masif.github.io/dsa/recursion/backtracking-subsets/
Generated from the handbook's tested code by tools/make_judge_ready.py. Paste the whole file into LeetCode.
"""


def combinations(n: int, k: int) -> list[list[int]]:
    """All ways to pick k numbers from 1..n, each list increasing."""
    result, path = [], []

    def choose(start: int) -> None:
        if len(path) == k:
            result.append(path[:])
            return
        need = k - len(path)
        for x in range(start, n - need + 2):  # prune: leave room for the rest
            path.append(x)
            choose(x + 1)
            path.pop()

    choose(1)
    return result


class Solution:
    def combine(self, n, k):
        return combinations(n=n, k=k)
