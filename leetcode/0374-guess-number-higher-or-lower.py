"""LeetCode 374. Guess Number Higher or Lower (Easy)
https://leetcode.com/problems/guess-number-higher-or-lower/

Explained in lesson 12.1: https://s-masif.github.io/dsa/core/binary-search/
Generated from the handbook's tested code by tools/make_judge_ready.py. Paste the whole file into LeetCode.
LeetCode provides guess() as a global function.
"""


def guess_number(n: int, guess) -> int:
    """guess(x) is LeetCode's API: -1 if x is too high, 1 if x is too low, 0 if x is the number."""
    lo, hi = 1, n
    while lo <= hi:
        mid = (lo + hi) // 2
        answer = guess(mid)
        if answer == 0:
            return mid
        if answer < 0:
            hi = mid - 1      # mid is too high
        else:
            lo = mid + 1      # mid is too low
    return -1                 # not reached: the number is always in 1..n


class Solution:
    def guessNumber(self, n):
        return guess_number(n, guess)
