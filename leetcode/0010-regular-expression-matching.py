"""LeetCode 10. Regular Expression Matching (Hard)
https://leetcode.com/problems/regular-expression-matching/

Explained in lesson 29.1: https://s-masif.github.io/dsa/dp/advanced-dp/
Generated from the handbook's tested code by tools/make_judge_ready.py. Paste the whole file into LeetCode.
"""


from functools import lru_cache


def is_match(s: str, p: str) -> bool:
    @lru_cache(maxsize=None)
    def match(i: int, j: int) -> bool:
        """Does s[i:] match the pattern p[j:]?"""
        if j == len(p):
            return i == len(s)
        first = i < len(s) and p[j] in (s[i], ".")       # does the next character match?
        if j + 1 < len(p) and p[j + 1] == "*":
            # "x*": use it zero times (skip it), or use it once and stay on the same pattern position
            return match(i, j + 2) or (first and match(i + 1, j))
        return first and match(i + 1, j + 1)
    return match(0, 0)


class Solution:
    def isMatch(self, s, p):
        return is_match(s=s, p=p)
