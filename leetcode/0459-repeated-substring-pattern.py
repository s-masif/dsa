"""LeetCode 459. Repeated Substring Pattern (Easy)
https://leetcode.com/problems/repeated-substring-pattern/

Explained in lesson 31.1: https://s-masif.github.io/dsa/extended/string-matching/
Generated from the handbook's tested code by tools/make_judge_ready.py. Paste the whole file into LeetCode.
"""


def prefix_function(s: str) -> list[int]:
    """pi[i] = length of the longest proper prefix of s[:i+1] that is also its suffix."""
    pi = [0] * len(s)
    k = 0
    for i in range(1, len(s)):
        while k and s[i] != s[k]:
            k = pi[k - 1]  # fall back to the next shorter border
        if s[i] == s[k]:
            k += 1
        pi[i] = k
    return pi


def repeated_substring_pattern(s: str) -> bool:
    border = prefix_function(s)[-1]          # longest proper prefix of s that is also a suffix
    period = len(s) - border                 # the shortest shift that maps s onto itself
    return border > 0 and len(s) % period == 0


class Solution:
    def repeatedSubstringPattern(self, s):
        return repeated_substring_pattern(s=s)
