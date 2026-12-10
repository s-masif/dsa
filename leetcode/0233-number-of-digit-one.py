"""LeetCode 233. Number of Digit One (Hard)
https://leetcode.com/problems/number-of-digit-one/

Explained in lesson 29.3: https://s-masif.github.io/dsa/dp/digit-dp/
Generated from the handbook's tested code by tools/make_judge_ready.py. Paste the whole file into LeetCode.
"""


from functools import cache


def count_digit_one(n: int) -> int:
    digits = str(n)

    @cache
    def count(pos: int, ones: int, tight: bool) -> int:
        """Total number of 1s over all ways to fill digits[pos:], given `ones` 1s already placed.
        tight: every digit so far equals n's digit, so this one can't go above n's digit."""
        if pos == len(digits):
            return ones                                  # one finished number, carrying `ones` 1s
        top = int(digits[pos]) if tight else 9
        return sum(count(pos + 1, ones + (d == 1), tight and d == top) for d in range(top + 1))
    return count(0, 0, True)


class Solution:
    def countDigitOne(self, n):
        return count_digit_one(n=n)
