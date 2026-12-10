"""LeetCode 115. Distinct Subsequences (Hard)
https://leetcode.com/problems/distinct-subsequences/

Explained in lesson 28.1: https://s-masif.github.io/dsa/dp/dp-2d/
Generated from the handbook's tested code by tools/make_judge_ready.py. Paste the whole file into LeetCode.
"""


def num_distinct(s: str, t: str) -> int:
    # ways[j] (after reading part of s): number of ways the letters read so far can form t[:j]
    ways = [1] + [0] * len(t)                      # the empty t can be formed exactly one way
    for ch in s:
        for j in range(len(t), 0, -1):             # right to left, so each letter of s is used once per t-position
            if t[j - 1] == ch:
                ways[j] += ways[j - 1]             # use ch as the j-th letter of t
    return ways[len(t)]


class Solution:
    def numDistinct(self, s, t):
        return num_distinct(s=s, t=t)
