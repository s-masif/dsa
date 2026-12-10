"""LeetCode 225. Implement Stack using Queues (Easy)
https://leetcode.com/problems/implement-stack-using-queues/

Explained in lesson 10.2: https://s-masif.github.io/dsa/core/queues/
Generated from the handbook's tested code by tools/make_judge_ready.py. Paste the whole file into LeetCode.
"""


from collections import deque


class MyStack:
    def __init__(self) -> None:
        self.q = deque()              # front of the queue = top of the stack

    def push(self, x: int) -> None:
        self.q.append(x)
        for _ in range(len(self.q) - 1):
            self.q.append(self.q.popleft())   # rotate the older items behind x, so x is at the front

    def pop(self) -> int:
        return self.q.popleft()

    def top(self) -> int:
        return self.q[0]

    def empty(self) -> bool:
        return not self.q
