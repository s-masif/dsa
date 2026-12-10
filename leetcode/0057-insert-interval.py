"""LeetCode 57. Insert Interval (Medium)
https://leetcode.com/problems/insert-interval/

Explained in lesson 13.2: https://s-masif.github.io/dsa/core/intervals/
Generated from the handbook's tested code by tools/make_judge_ready.py. Paste the whole file into LeetCode.
"""


def insert_interval(intervals: list[list[int]], new: list[int]) -> list[list[int]]:
    """intervals are sorted and non-overlapping; insert new and merge where needed."""
    result = []
    start, end = new
    i = 0
    while i < len(intervals) and intervals[i][1] < start:  # entirely before new
        result.append(intervals[i])
        i += 1
    while i < len(intervals) and intervals[i][0] <= end:  # overlaps new: absorb it
        start = min(start, intervals[i][0])
        end = max(end, intervals[i][1])
        i += 1
    result.append([start, end])
    result.extend(intervals[i:])  # entirely after new
    return result


def insert(intervals: list[list[int]], newInterval: list[int]) -> list[list[int]]:  # noqa: N803
    return insert_interval(intervals, newInterval)


class Solution:
    def insert(self, intervals, newInterval):
        return insert(intervals=intervals, newInterval=newInterval)
