"""LeetCode 371. Sum of Two Integers (Medium)
https://leetcode.com/problems/sum-of-two-integers/

Explained in lesson 30.1: https://s-masif.github.io/dsa/extended/bit-manipulation/
Generated from the handbook's tested code by tools/make_judge_ready.py. Paste the whole file into LeetCode.
"""


def add_32bit(a: int, b: int) -> int:
    """a + b without + or -, as 32-bit two's complement (as Java/C++ would compute)."""
    MASK, MAX = 0xFFFFFFFF, 0x7FFFFFFF
    a, b = a & MASK, b & MASK
    while b:
        a, b = (a ^ b) & MASK, ((a & b) << 1) & MASK  # sum without carries, and the carries
    return a if a <= MAX else ~(a ^ MASK)  # turn the 32-bit pattern back into a Python int


class Solution:
    def getSum(self, a, b):
        return add_32bit(a=a, b=b)
