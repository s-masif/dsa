"""LeetCode 155. Min Stack (Medium)
https://leetcode.com/problems/min-stack/

Explained in lesson 10.1: https://s-masif.github.io/dsa/core/stacks/
Generated from the handbook's tested code by tools/make_judge_ready.py. Paste the whole file into LeetCode.
"""


class MinStack:
    def __init__(self) -> None:
        self.items = []  # pairs (value, minimum of the stack up to here)

    def push(self, x: int) -> None:
        low = min(x, self.items[-1][1]) if self.items else x
        self.items.append((x, low))

    def pop(self) -> None:
        self.items.pop()

    def top(self) -> int:
        return self.items[-1][0]

    def get_min(self) -> int:
        return self.items[-1][1]


MinStack.getMin = MinStack.get_min
