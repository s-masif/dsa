"""LeetCode 295. Find Median from Data Stream (Hard)
https://leetcode.com/problems/find-median-from-data-stream/

Explained in lesson 19.2: https://s-masif.github.io/dsa/trees/heap-patterns/
Generated from the handbook's tested code by tools/make_judge_ready.py. Paste the whole file into LeetCode.
"""


import heapq


class RunningMedian:
    """Median of all numbers added so far, with O(log n) add and O(1) median."""

    def __init__(self) -> None:
        self.low = []  # max-heap (values negated) holding the smaller half
        self.high = []  # min-heap holding the larger half

    def add(self, x: int) -> None:
        heapq.heappush(self.low, -x)
        heapq.heappush(self.high, -heapq.heappop(self.low))  # largest of low moves to high
        if len(self.high) > len(self.low):  # keep low the same size or one larger
            heapq.heappush(self.low, -heapq.heappop(self.high))

    def median(self) -> float:
        if len(self.low) > len(self.high):
            return -self.low[0]
        return (-self.low[0] + self.high[0]) / 2


class MedianFinder:
    """LeetCode's method names over the RunningMedian of this lesson."""

    def __init__(self) -> None:
        self.m = RunningMedian()

    def add_num(self, num: int) -> None:
        self.m.add(num)

    def find_median(self) -> float:
        return self.m.median()


MedianFinder.addNum = MedianFinder.add_num
MedianFinder.findMedian = MedianFinder.find_median
