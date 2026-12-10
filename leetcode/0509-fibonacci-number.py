"""LeetCode 509. Fibonacci Number (Easy)
https://leetcode.com/problems/fibonacci-number/

Explained in lesson 14.1: https://s-masif.github.io/dsa/recursion/recursion/
Generated from the handbook's tested code by tools/make_judge_ready.py. Paste the whole file into LeetCode.
"""


from functools import lru_cache


@lru_cache(maxsize=None)
def fib_memo(n: int) -> int:
    if n < 2:
        return n
    return fib_memo(n - 1) + fib_memo(n - 2)


class Solution:
    def fib(self, n):
        return fib_memo(n=n)
