"""LeetCode 647. Palindromic Substrings (Medium)
https://leetcode.com/problems/palindromic-substrings/

Explained in lesson 28.1: https://s-masif.github.io/dsa/dp/dp-2d/
Generated from the handbook's tested code by tools/make_judge_ready.py. Paste the whole file into LeetCode.
"""


def count_substrings(s: str) -> int:
    n = len(s)
    pal = [[False] * n for _ in range(n)]          # pal[i][j]: is s[i..j] a palindrome?
    count = 0
    for i in range(n - 1, -1, -1):                  # i from the right, so pal[i + 1][...] is ready
        for j in range(i, n):
            # ends match, and the inside (if there is one) is a palindrome
            if s[i] == s[j] and (j - i < 2 or pal[i + 1][j - 1]):
                pal[i][j] = True
                count += 1
    return count


class Solution:
    def countSubstrings(self, s):
        return count_substrings(s=s)
