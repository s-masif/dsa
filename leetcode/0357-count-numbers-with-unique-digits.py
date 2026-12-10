"""LeetCode 357. Count Numbers with Unique Digits (Medium)
https://leetcode.com/problems/count-numbers-with-unique-digits/

Explained in lesson 29.3: https://s-masif.github.io/dsa/dp/digit-dp/
Generated from the handbook's tested code by tools/make_judge_ready.py. Paste the whole file into LeetCode.
"""


from functools import cache


def count_numbers_with_unique_digits(n: int) -> int:
    @cache
    def count(pos: int, used: int, started: bool) -> int:
        """Ways to fill the remaining n - pos positions. used: bit d set when digit d is taken.
        Leading zeros don't count as used, so 0..9 stay free until the number starts."""
        if pos == n:
            return 1                                     # includes 0 itself (all positions skipped)
        ways = 0
        for d in range(10):
            if not started and d == 0:
                ways += count(pos + 1, used, False)      # still a leading zero
            elif not used >> d & 1:
                ways += count(pos + 1, used | 1 << d, True)
        return ways
    return count(0, 0, False)


class Solution:
    def countNumbersWithUniqueDigits(self, n):
        return count_numbers_with_unique_digits(n=n)
