"""LeetCode 902. Numbers At Most N Given Digit Set (Hard)
https://leetcode.com/problems/numbers-at-most-n-given-digit-set/

Explained in lesson 29.3: https://s-masif.github.io/dsa/dp/digit-dp/
Generated from the handbook's tested code by tools/make_judge_ready.py. Paste the whole file into LeetCode.
"""


from functools import cache


def at_most_n_given_digit_set(digits: list[str], n: int) -> int:
    allowed = sorted(int(d) for d in digits)
    s = str(n)

    @cache
    def count(pos: int, tight: bool, started: bool) -> int:
        """Ways to fill s[pos:]. started: a real (non-zero) digit has been placed; before that,
        a skipped position stands for a shorter number, i.e. a leading zero."""
        if pos == len(s):
            return 1 if started else 0                   # the all-skipped "number" isn't positive
        top = int(s[pos]) if tight else 9
        ways = 0 if started else count(pos + 1, False, False)   # skip: the number will be shorter than n
        for d in allowed:
            if d > top:
                break
            ways += count(pos + 1, tight and d == top, True)
        return ways
    return count(0, True, False)


class Solution:
    def atMostNGivenDigitSet(self, digits, n):
        return at_most_n_given_digit_set(digits=digits, n=n)
