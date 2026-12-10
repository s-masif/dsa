"""LeetCode 600. Non-negative Integers without Consecutive Ones (Hard)
https://leetcode.com/problems/non-negative-integers-without-consecutive-ones/

Explained in lesson 29.3: https://s-masif.github.io/dsa/dp/digit-dp/
Generated from the handbook's tested code by tools/make_judge_ready.py. Paste the whole file into LeetCode.
"""


from functools import cache


def find_integers(n: int) -> int:
    bits = bin(n)[2:]

    @cache
    def count(pos: int, prev_one: bool, tight: bool) -> int:
        if pos == len(bits):
            return 1
        top = int(bits[pos]) if tight else 1
        ways = 0
        for b in range(top + 1):
            if b == 1 and prev_one:
                continue                                 # would make two 1s in a row
            ways += count(pos + 1, b == 1, tight and b == top)
        return ways
    return count(0, False, True)


class Solution:
    def findIntegers(self, n):
        return find_integers(n=n)
