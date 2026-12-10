"""LeetCode 191. Number of 1 Bits (Easy)
https://leetcode.com/problems/number-of-1-bits/

Explained in lesson 30.1: https://s-masif.github.io/dsa/extended/bit-manipulation/
Generated from the handbook's tested code by tools/make_judge_ready.py. Paste the whole file into LeetCode.
"""


def count_set_bits(x: int) -> int:
    """Number of 1 bits in x >= 0. Each step clears the lowest set bit."""
    count = 0
    while x:
        x &= x - 1
        count += 1
    return count


def hamming_weight(n: int) -> int:
    return count_set_bits(n)


class Solution:
    def hammingWeight(self, n):
        return hamming_weight(n=n)
