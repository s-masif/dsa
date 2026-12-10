"""LeetCode 214. Shortest Palindrome (Hard)
https://leetcode.com/problems/shortest-palindrome/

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


def shortest_palindrome(s: str) -> str:
    # The longest palindromic prefix of s is the longest prefix of s that is also a suffix of reversed(s).
    pi = prefix_function(s + "#" + s[::-1])  # "#" stops a border from running across the middle
    keep = pi[-1]                            # length of that longest palindromic prefix
    return s[keep:][::-1] + s                # mirror the rest in front


class Solution:
    def shortestPalindrome(self, s):
        return shortest_palindrome(s=s)
