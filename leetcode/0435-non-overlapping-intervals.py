"""LeetCode 435. Non-overlapping Intervals (Medium)
https://leetcode.com/problems/non-overlapping-intervals/

Explained in lesson 26.1: https://s-masif.github.io/dsa/dp/greedy/
Generated from the handbook's tested code by tools/make_judge_ready.py. Paste the whole file into LeetCode.
"""


def max_non_overlapping(intervals: list[list[int]]) -> int:
    """Most intervals [start, end) that can be chosen with no two overlapping."""
    count, last_end = 0, float("-inf")
    for start, end in sorted(intervals, key=lambda iv: iv[1]):  # earliest end first
        if start >= last_end:  # compatible with everything chosen so far
            count += 1
            last_end = end
    return count


def erase_overlap_intervals(intervals: list[list[int]]) -> int:
    return len(intervals) - max_non_overlapping(intervals)   # keep as many as possible, remove the rest


class Solution:
    def eraseOverlapIntervals(self, intervals):
        return erase_overlap_intervals(intervals=intervals)
