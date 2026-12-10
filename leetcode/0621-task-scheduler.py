"""LeetCode 621. Task Scheduler (Medium)
https://leetcode.com/problems/task-scheduler/

Explained in lesson 19.2: https://s-masif.github.io/dsa/trees/heap-patterns/
Generated from the handbook's tested code by tools/make_judge_ready.py. Paste the whole file into LeetCode.
"""


from collections import Counter
from collections import deque
import heapq


def least_interval(tasks: list[str], n: int) -> int:
    ready = [-c for c in Counter(tasks).values()]   # max-heap of remaining counts, one per task letter
    heapq.heapify(ready)
    cooling = deque()                               # (time it becomes ready again, negated count)
    time = 0
    while ready or cooling:
        time += 1
        if ready:
            left = heapq.heappop(ready) + 1         # run the task with the most copies left
            if left:
                cooling.append((time + n, left))    # it may run again after n more intervals
        if cooling and cooling[0][0] == time:
            heapq.heappush(ready, cooling.popleft()[1])
    return time


class Solution:
    def leastInterval(self, tasks, n):
        return least_interval(tasks=tasks, n=n)
