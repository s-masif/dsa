"""LeetCode 1143. Longest Common Subsequence (Medium)
https://leetcode.com/problems/longest-common-subsequence/

Explained in lesson 28.1: https://s-masif.github.io/dsa/dp/dp-2d/
Generated from the handbook's tested code by tools/make_judge_ready.py. Paste the whole file into LeetCode.
"""


def lcs_length(a: str, b: str) -> int:
    """Length of the longest common subsequence."""
    # L[i][j] = LCS of a[:i] and b[:j]; row 0 and column 0 are empty prefixes
    L = [[0] * (len(b) + 1) for _ in range(len(a) + 1)]
    for i in range(1, len(a) + 1):
        for j in range(1, len(b) + 1):
            if a[i - 1] == b[j - 1]:
                L[i][j] = L[i - 1][j - 1] + 1  # match: extend the LCS of both shorter prefixes
            else:
                L[i][j] = max(L[i - 1][j], L[i][j - 1])  # drop the last char of a or of b
    return L[len(a)][len(b)]


def lcs_lc(text1: str, text2: str) -> int:
    return lcs_length(text1, text2)


class Solution:
    def longestCommonSubsequence(self, text1, text2):
        return lcs_lc(text1=text1, text2=text2)
