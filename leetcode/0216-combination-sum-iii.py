"""LeetCode 216. Combination Sum III (Medium)
https://leetcode.com/problems/combination-sum-iii/

Explained in lesson 16.1: https://s-masif.github.io/dsa/recursion/backtracking-subsets/
Generated from the handbook's tested code by tools/make_judge_ready.py. Paste the whole file into LeetCode.
"""


def combination_sum3(k: int, n: int) -> list[list[int]]:
    out, path = [], []

    def choose(start: int, remaining: int) -> None:
        if len(path) == k:
            if remaining == 0:
                out.append(path[:])
            return
        for d in range(start, 10):
            if d > remaining:
                break                 # digits only grow from here, so every later one is too big as well
            path.append(d)
            choose(d + 1, remaining - d)   # d + 1: each digit is used at most once
            path.pop()

    choose(1, n)
    return out


class Solution:
    def combinationSum3(self, k, n):
        return combination_sum3(k=k, n=n)
