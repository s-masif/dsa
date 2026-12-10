"""LeetCode 91. Decode Ways (Medium)
https://leetcode.com/problems/decode-ways/

Explained in lesson 27.3: https://s-masif.github.io/dsa/dp/dp-1d/
Generated from the handbook's tested code by tools/make_judge_ready.py. Paste the whole file into LeetCode.
"""


def decode_ways(s: str) -> int:
    """Ways to read a digit string as letters A=1 .. Z=26."""
    ways = [1] + [0] * len(s)  # ways[i]: ways to decode s[:i]
    for i in range(1, len(s) + 1):
        if s[i - 1] != "0":
            ways[i] += ways[i - 1]  # last letter uses one digit
        if i >= 2 and "10" <= s[i - 2:i] <= "26":
            ways[i] += ways[i - 2]  # last letter uses two digits
    return ways[len(s)]


class Solution:
    def numDecodings(self, s):
        return decode_ways(s=s)
