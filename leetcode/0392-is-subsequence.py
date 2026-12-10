"""LeetCode 392. Is Subsequence (Easy)
https://leetcode.com/problems/is-subsequence/

Explained in lesson 6.2: https://s-masif.github.io/dsa/core/two-pointers-same-direction/
Generated from the handbook's tested code by tools/make_judge_ready.py. Paste the whole file into LeetCode.
"""


def is_subsequence(s: str, t: str) -> bool:
    i = 0  # how many letters of s we have matched so far
    for ch in t:
        if i < len(s) and s[i] == ch:
            i += 1
    return i == len(s)


class Solution:
    def isSubsequence(self, s, t):
        return is_subsequence(s=s, t=t)
