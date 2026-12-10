"""LeetCode 1137. N-th Tribonacci Number (Easy)
https://leetcode.com/problems/n-th-tribonacci-number/

Explained in lesson 14.2: https://s-masif.github.io/dsa/recursion/recursion-trees/
Generated from the handbook's tested code by tools/make_judge_ready.py. Paste the whole file into LeetCode.
"""


from functools import lru_cache


def tribonacci(n: int) -> int:
    @lru_cache(maxsize=None)
    def t(k: int) -> int:
        if k == 0:
            return 0
        if k <= 2:
            return 1
        return t(k - 1) + t(k - 2) + t(k - 3)   # three calls, but each t(k) is computed only once
    return t(n)


class Solution:
    def tribonacci(self, n):
        return tribonacci(n=n)
