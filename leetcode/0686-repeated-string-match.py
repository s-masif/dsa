"""LeetCode 686. Repeated String Match (Medium)
https://leetcode.com/problems/repeated-string-match/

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


def repeated_string_match(a: str, b: str) -> int:
    times = -(-len(b) // len(a))             # fewest copies whose length is at least len(b)
    for extra in (0, 1):                     # b may also start part-way into the first copy
        if find_all_kmp(a * (times + extra), b):
            return times + extra
    return -1


class Solution:
    def repeatedStringMatch(self, a, b):
        return repeated_string_match(a=a, b=b)
