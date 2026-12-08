"""Lesson 10.2 worked problems: queues and deques."""
from collections import deque

from dsa.u10_stacks import QueueWithTwoStacks
from dsa.worked import lc


# --8<-- [start:lc933]
class RecentCounter:
    def __init__(self) -> None:
        self.calls = deque()          # times of recent calls, oldest at the front

    def ping(self, t: int) -> int:
        self.calls.append(t)          # times only increase, so the newest goes at the back
        while self.calls[0] < t - 3000:
            self.calls.popleft()      # too old for this and for every later ping
        return len(self.calls)
# --8<-- [end:lc933]


class _RecentBrute:
    def __init__(self):
        self.times = []

    def ping(self, t):
        self.times.append(t)
        return sum(t - 3000 <= x <= t for x in self.times)


def _gen_pings(rng):
    ops, args, t = ["RecentCounter"], [[]], 0
    for _ in range(rng.randint(1, 15)):
        t += rng.randint(1, 2500)
        ops.append("ping")
        args.append([t])
    return ops, args


lc(933, compare="design", brute=_RecentBrute, gen=_gen_pings)(RecentCounter)


class _QueueBrute:
    def __init__(self):
        self.items = []

    def push(self, x):
        self.items.append(x)

    def pop(self):
        return self.items.pop(0)

    def peek(self):
        return self.items[0]

    def empty(self):
        return not self.items


def _gen_queue_ops(rng, name, take=("pop", "peek")):
    ops, args, size = [name], [[]], 0
    for _ in range(rng.randint(1, 15)):
        r = rng.random()
        if size and r < 0.45:
            op = rng.choice(take)
            ops.append(op)
            args.append([])
            size -= op == "pop"
        elif r < 0.55:
            ops.append("empty")
            args.append([])
        else:
            ops.append("push")
            args.append([rng.randint(1, 9)])
            size += 1
    return ops, args


lc(232, compare="design", brute=_QueueBrute, gen=lambda rng: _gen_queue_ops(rng, "MyQueue"))(QueueWithTwoStacks)


# --8<-- [start:lc225]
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
# --8<-- [end:lc225]


class _StackBrute:
    def __init__(self):
        self.items = []

    def push(self, x):
        self.items.append(x)

    def pop(self):
        return self.items.pop()

    def top(self):
        return self.items[-1]

    def empty(self):
        return not self.items


lc(225, compare="design", brute=_StackBrute,
   gen=lambda rng: _gen_queue_ops(rng, "MyStack", take=("pop", "top")))(MyStack)
