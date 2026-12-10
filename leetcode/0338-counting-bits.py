"""LeetCode 338. Counting Bits (Easy)
https://leetcode.com/problems/counting-bits/

Explained in lesson 30.1: https://s-masif.github.io/dsa/extended/bit-manipulation/
Generated from the handbook's tested code by tools/make_judge_ready.py. Paste the whole file into LeetCode.
"""


def bits_up_to(n: int) -> list[int]:
    """ones[i] = number of 1 bits in i, for i = 0..n, in O(n)."""
    ones = [0] * (n + 1)
    for i in range(1, n + 1):
        ones[i] = ones[i >> 1] + (i & 1)  # i without its last bit, plus that bit
    return ones


class Solution:
    def countBits(self, n):
        return bits_up_to(n=n)
