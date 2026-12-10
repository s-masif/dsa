"""LeetCode 205. Isomorphic Strings (Easy)
https://leetcode.com/problems/isomorphic-strings/

Explained in lesson 5.1: https://s-masif.github.io/dsa/core/hash-maps/
Generated from the handbook's tested code by tools/make_judge_ready.py. Paste the whole file into LeetCode.
"""


def is_isomorphic(s: str, t: str) -> bool:
    s_to_t, t_to_s = {}, {}
    for a, b in zip(s, t):
        if s_to_t.get(a, b) != b or t_to_s.get(b, a) != a:
            return False          # a is already mapped elsewhere, or b is already taken by another letter
        s_to_t[a] = b
        t_to_s[b] = a
    return True


class Solution:
    def isIsomorphic(self, s, t):
        return is_isomorphic(s=s, t=t)
