"""LeetCode 97. Interleaving String (Medium)
https://leetcode.com/problems/interleaving-string/

Explained in lesson 28.1: https://s-masif.github.io/dsa/dp/dp-2d/
Generated from the handbook's tested code by tools/make_judge_ready.py. Paste the whole file into LeetCode.
"""


def is_interleave(s1: str, s2: str, s3: str) -> bool:
    if len(s1) + len(s2) != len(s3):
        return False
    # ok[j] (for the current i): can s1[:i] and s2[:j] interleave into s3[:i + j]?
    ok = [False] * (len(s2) + 1)
    for i in range(len(s1) + 1):
        for j in range(len(s2) + 1):
            if i == 0 and j == 0:
                ok[j] = True
            else:
                from_s1 = i > 0 and ok[j] and s1[i - 1] == s3[i + j - 1]       # last letter came from s1
                from_s2 = j > 0 and ok[j - 1] and s2[j - 1] == s3[i + j - 1]   # last letter came from s2
                ok[j] = from_s1 or from_s2
    return ok[len(s2)]


class Solution:
    def isInterleave(self, s1, s2, s3):
        return is_interleave(s1=s1, s2=s2, s3=s3)
