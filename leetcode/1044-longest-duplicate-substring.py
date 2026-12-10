"""LeetCode 1044. Longest Duplicate Substring (Hard)
https://leetcode.com/problems/longest-duplicate-substring/

Explained in lesson 31.1: https://s-masif.github.io/dsa/extended/string-matching/
Generated from the handbook's tested code by tools/make_judge_ready.py. Paste the whole file into LeetCode.
"""


def longest_dup_substring(s: str) -> str:
    base, mod = 131, (1 << 61) - 1
    n = len(s)
    prefix, power = [0] * (n + 1), [1] * (n + 1)
    for i, ch in enumerate(s):
        prefix[i + 1] = (prefix[i] * base + ord(ch)) % mod
        power[i + 1] = power[i] * base % mod

    def repeated(length: int) -> int:
        """Start of a substring of this length that appears twice, or -1."""
        seen = {}
        for start in range(n - length + 1):
            h = (prefix[start + length] - prefix[start] * power[length]) % mod   # hash of s[start:start+length]
            for other in seen.get(h, ()):
                if s[other:other + length] == s[start:start + length]:      # confirm: hashes can collide
                    return start
            seen.setdefault(h, []).append(start)
        return -1

    lo, hi, best = 1, n - 1, ""              # if length L repeats, so does every shorter length: binary search
    while lo <= hi:
        mid = (lo + hi) // 2
        start = repeated(mid)
        if start >= 0:
            best, lo = s[start:start + mid], mid + 1
        else:
            hi = mid - 1
    return best


class Solution:
    def longestDupSubstring(self, s):
        return longest_dup_substring(s=s)
