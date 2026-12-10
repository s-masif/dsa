"""LeetCode 50. Pow(x, n) (Medium)
https://leetcode.com/problems/powx-n/

Explained in lesson 14.1: https://s-masif.github.io/dsa/recursion/recursion/
Generated from the handbook's tested code by tools/make_judge_ready.py. Paste the whole file into LeetCode.
"""


def power(x: float, n: int) -> float:
    """x ** n for integer n >= 0, using O(log n) multiplications."""
    if n == 0:
        return 1
    half = power(x, n // 2)  # solve a problem half the size, once
    return half * half if n % 2 == 0 else half * half * x


def my_pow(x: float, n: int) -> float:
    if n < 0:
        return 1 / power(x, -n)   # x to the power -n is 1 / x to the power n
    return power(x, n)            # the halving recursion: O(log n) multiplications


class Solution:
    def myPow(self, x, n):
        return my_pow(x=x, n=n)
