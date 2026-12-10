"""LeetCode 372. Super Pow (Medium)
https://leetcode.com/problems/super-pow/

Explained in lesson 34.1: https://s-masif.github.io/dsa/extended/number-theory-randomness/
Generated from the handbook's tested code by tools/make_judge_ready.py. Paste the whole file into LeetCode.
"""


def super_pow(a: int, b: list[int]) -> int:
    result = 1
    for digit in b:                       # a^(10x + d) = (a^x)^10 * a^d, reading b's digits left to right
        result = pow(result, 10, 1337) * pow(a, digit, 1337) % 1337
    return result


class Solution:
    def superPow(self, a, b):
        return super_pow(a=a, b=b)
