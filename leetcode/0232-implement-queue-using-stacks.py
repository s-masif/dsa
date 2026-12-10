"""LeetCode 232. Implement Queue using Stacks (Easy)
https://leetcode.com/problems/implement-queue-using-stacks/

Explained in lesson 10.2: https://s-masif.github.io/dsa/core/queues/
Generated from the handbook's tested code by tools/make_judge_ready.py. Paste the whole file into LeetCode.
"""


class QueueWithTwoStacks:
    def __init__(self) -> None:
        self.inbox, self.outbox = [], []

    def push(self, x) -> None:
        self.inbox.append(x)

    def pop(self):
        self._refill()
        return self.outbox.pop()

    def peek(self):
        self._refill()
        return self.outbox[-1]

    def empty(self) -> bool:
        return not self.inbox and not self.outbox

    def _refill(self) -> None:
        if not self.outbox:  # only when empty: each item moves once
            while self.inbox:
                self.outbox.append(self.inbox.pop())


MyQueue = QueueWithTwoStacks
