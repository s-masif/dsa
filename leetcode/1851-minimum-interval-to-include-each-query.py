"""LeetCode 1851. Minimum Interval to Include Each Query (Hard)
https://leetcode.com/problems/minimum-interval-to-include-each-query/

Explained in lesson 19.2: https://s-masif.github.io/dsa/trees/heap-patterns/
Generated from the handbook's tested code by tools/make_judge_ready.py. Paste the whole file into LeetCode.
"""


import heapq


def min_interval(intervals: list[list[int]], queries: list[int]) -> list[int]:
    intervals = sorted(intervals)                     # by left end
    answer = [-1] * len(queries)
    heap, i = [], 0                                   # (size, right end) of intervals that have started
    for q, idx in sorted((q, idx) for idx, q in enumerate(queries)):   # answer queries from left to right
        while i < len(intervals) and intervals[i][0] <= q:
            left, right = intervals[i]
            heapq.heappush(heap, (right - left + 1, right))
            i += 1
        while heap and heap[0][1] < q:
            heapq.heappop(heap)                       # ended before q: useless now and for every later query
        if heap:
            answer[idx] = heap[0][0]
    return answer


class Solution:
    def minInterval(self, intervals, queries):
        return min_interval(intervals=intervals, queries=queries)
