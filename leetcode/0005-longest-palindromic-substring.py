"""LeetCode 5. Longest Palindromic Substring (Medium)
https://leetcode.com/problems/longest-palindromic-substring/

Explained in lesson 28.1: https://s-masif.github.io/dsa/dp/dp-2d/
Generated from the handbook's tested code by tools/make_judge_ready.py. Paste the whole file into LeetCode.
"""


def longest_palindrome(s: str) -> str:
    best_start, best_len = 0, 1
    for centre in range(2 * len(s) - 1):           # 2n - 1 centres: on each letter and between each pair
        lo, hi = centre // 2, (centre + 1) // 2
        while lo >= 0 and hi < len(s) and s[lo] == s[hi]:
            lo, hi = lo - 1, hi + 1                # grow outwards while the ends match
        length = hi - lo - 1
        if length > best_len:
            best_start, best_len = lo + 1, length
    return s[best_start:best_start + best_len]


class Solution:
    def longestPalindrome(self, s):
        return longest_palindrome(s=s)
