"""LeetCode 190. Reverse Bits (Easy)
https://leetcode.com/problems/reverse-bits/

Explained in lesson 30.1: https://s-masif.github.io/dsa/extended/bit-manipulation/
Generated from the handbook's tested code by tools/make_judge_ready.py. Paste the whole file into LeetCode.
"""


def reverse_bits(n: int) -> int:
    result = 0
    for _ in range(32):                 # exactly 32 bits, including leading zeros
        result = (result << 1) | (n & 1)    # take n's lowest bit and append it to result
        n >>= 1
    return result


class Solution:
    def reverseBits(self, n):
        return reverse_bits(n=n)
