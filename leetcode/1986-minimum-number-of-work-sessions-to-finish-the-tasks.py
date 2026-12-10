"""LeetCode 1986. Minimum Number of Work Sessions to Finish the Tasks (Medium)
https://leetcode.com/problems/minimum-number-of-work-sessions-to-finish-the-tasks/

Explained in lesson 29.1: https://s-masif.github.io/dsa/dp/advanced-dp/
Generated from the handbook's tested code by tools/make_judge_ready.py. Paste the whole file into LeetCode.
"""


def min_sessions(tasks: list[int], sessionTime: int) -> int:  # noqa: N803
    n = len(tasks)
    # best[mask]: for the tasks in mask, (fewest sessions, least time used in the last session)
    best = [(n + 1, 0)] * (1 << n)
    best[0] = (1, 0)                          # one empty session open
    for mask in range(1 << n):
        sessions, used = best[mask]
        for i in range(n):
            if mask >> i & 1:
                continue
            if used + tasks[i] <= sessionTime:
                option = (sessions, used + tasks[i])       # fits in the current session
            else:
                option = (sessions + 1, tasks[i])          # start a new session with it
            new = mask | 1 << i
            best[new] = min(best[new], option)             # fewer sessions first, then less time used
    return best[(1 << n) - 1][0]


class Solution:
    def minSessions(self, tasks, sessionTime):
        return min_sessions(tasks=tasks, sessionTime=sessionTime)
