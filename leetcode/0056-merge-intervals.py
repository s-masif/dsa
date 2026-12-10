"""LeetCode 56. Merge Intervals (Medium)
https://leetcode.com/problems/merge-intervals/

Explained in lesson 13.2: https://s-masif.github.io/dsa/core/intervals/
Generated from the handbook's tested code by tools/make_judge_ready.py. Paste the whole file into LeetCode.
"""


def merge_intervals(intervals: list[list[int]]) -> list[list[int]]:
    """Merge overlapping closed intervals [start, end]. Touching ones ([1,2],[2,3]) merge too."""
    merged = []
    for start, end in sorted(intervals):  # by start
        if merged and start <= merged[-1][1]:  # overlaps the last merged interval
            merged[-1][1] = max(merged[-1][1], end)
        else:
            merged.append([start, end])
    return merged


class Solution:
    def merge(self, intervals):
        return merge_intervals(intervals=intervals)
