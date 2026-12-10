"""LeetCode 933. Number of Recent Calls (Easy)
https://leetcode.com/problems/number-of-recent-calls/

Explained in lesson 10.2: https://s-masif.github.io/dsa/core/queues/
Generated from the handbook's tested code by tools/make_judge_ready.py. Paste the whole file into LeetCode.
"""


from collections import deque


class RecentCounter:
    def __init__(self) -> None:
        self.calls = deque()          # times of recent calls, oldest at the front

    def ping(self, t: int) -> int:
        self.calls.append(t)          # times only increase, so the newest goes at the back
        while self.calls[0] < t - 3000:
            self.calls.popleft()      # too old for this and for every later ping
        return len(self.calls)
