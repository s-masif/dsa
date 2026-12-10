"""LeetCode 703. Kth Largest Element in a Stream (Easy)
https://leetcode.com/problems/kth-largest-element-in-a-stream/

Explained in lesson 19.1: https://s-masif.github.io/dsa/trees/heaps/
Generated from the handbook's tested code by tools/make_judge_ready.py. Paste the whole file into LeetCode.
"""


import heapq


class KthLargest:
    def __init__(self, k: int, nums: list[int]) -> None:
        self.k = k
        self.heap = []                   # the k largest values seen so far; the smallest of them is heap[0]
        for x in nums:
            self.add(x)

    def add(self, val: int) -> int:
        heapq.heappush(self.heap, val)
        if len(self.heap) > self.k:
            heapq.heappop(self.heap)     # drop the smallest: it can't be among the k largest any more
        return self.heap[0]              # the smallest of the k largest is the k-th largest
