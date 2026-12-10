"""LeetCode 202. Happy Number (Easy)
https://leetcode.com/problems/happy-number/

Explained in lesson 11.2: https://s-masif.github.io/dsa/core/linked-list-techniques/
Generated from the handbook's tested code by tools/make_judge_ready.py. Paste the whole file into LeetCode.
"""


def is_happy(n: int) -> bool:
    def step(x: int) -> int:
        return sum(int(d) ** 2 for d in str(x))
    slow, fast = n, step(n)
    while fast != 1 and slow != fast:        # the numbers either reach 1 or go round a cycle
        slow, fast = step(slow), step(step(fast))
    return fast == 1


class Solution:
    def isHappy(self, n):
        return is_happy(n=n)
