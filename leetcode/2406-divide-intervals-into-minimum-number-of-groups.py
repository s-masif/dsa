"""LeetCode 2406. Divide Intervals Into Minimum Number of Groups (Medium)
https://leetcode.com/problems/divide-intervals-into-minimum-number-of-groups/

Explained in lesson 13.2: https://s-masif.github.io/dsa/core/intervals/
Generated from the handbook's tested code by tools/make_judge_ready.py. Paste the whole file into LeetCode.
"""


def min_groups(intervals: list[list[int]]) -> int:
    events = []
    for left, right in intervals:
        events.append((left, 1))        # the interval starts
        events.append((right + 1, -1))  # closed interval: it still occupies `right`, so it ends just after
    events.sort()                       # at equal times, -1 sorts before +1
    open_now = most = 0
    for _, change in events:
        open_now += change
        most = max(most, open_now)
    return most                         # groups needed = the most intervals sharing one point


class Solution:
    def minGroups(self, intervals):
        return min_groups(intervals=intervals)
