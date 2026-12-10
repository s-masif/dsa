"""LeetCode 7. Reverse Integer (Medium)
https://leetcode.com/problems/reverse-integer/

Explained in lesson 30.1: https://s-masif.github.io/dsa/extended/bit-manipulation/
Generated from the handbook's tested code by tools/make_judge_ready.py. Paste the whole file into LeetCode.
"""


def reverse_integer(x: int) -> int:
    limit = 2**31 - 1 if x >= 0 else 2**31     # the largest size the result may have, by sign
    rest, result = abs(x), 0
    while rest:
        rest, digit = divmod(rest, 10)
        # Check BEFORE growing: result * 10 + digit <= limit  <=>  result <= (limit - digit) // 10.
        # This never builds a number outside the 32-bit range, as the problem asks.
        if result > (limit - digit) // 10:
            return 0
        result = result * 10 + digit
    return result if x >= 0 else -result


class Solution:
    def reverse(self, x):
        return reverse_integer(x=x)
