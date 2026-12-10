"""LeetCode 1200. Minimum Absolute Difference (Easy)
https://leetcode.com/problems/minimum-absolute-difference/

Explained in lesson 13.1: https://s-masif.github.io/dsa/core/sorting-as-a-tool/
Generated from the handbook's tested code by tools/make_judge_ready.py. Paste the whole file into LeetCode.
"""


def minimum_abs_difference(arr: list[int]) -> list[list[int]]:
    s = sorted(arr)
    best = min(b - a for a, b in zip(s, s[1:]))         # the closest pair is always a pair of neighbours
    return [[a, b] for a, b in zip(s, s[1:]) if b - a == best]   # already in ascending order


class Solution:
    def minimumAbsDifference(self, arr):
        return minimum_abs_difference(arr=arr)
