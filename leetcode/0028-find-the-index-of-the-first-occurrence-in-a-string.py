"""LeetCode 28. Find the Index of the First Occurrence in a String (Easy)
https://leetcode.com/problems/find-the-index-of-the-first-occurrence-in-a-string/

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


def find_all_kmp(text: str, pattern: str) -> list[int]:
    if not pattern:
        return list(range(len(text) + 1))
    pi = prefix_function(pattern)
    found, k = [], 0
    for i, ch in enumerate(text):
        while k and ch != pattern[k]:
            k = pi[k - 1]
        if ch == pattern[k]:
            k += 1
        if k == len(pattern):
            found.append(i - k + 1)
            k = pi[k - 1]  # keep going: matches may overlap
    return found


def str_str(haystack: str, needle: str) -> int:
    found = find_all_kmp(haystack, needle)
    return found[0] if found else -1


class Solution:
    def strStr(self, haystack, needle):
        return str_str(haystack=haystack, needle=needle)
