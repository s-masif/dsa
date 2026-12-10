"""LeetCode 1046. Last Stone Weight (Easy)
https://leetcode.com/problems/last-stone-weight/

Explained in lesson 19.1: https://s-masif.github.io/dsa/trees/heaps/
Generated from the handbook's tested code by tools/make_judge_ready.py. Paste the whole file into LeetCode.
"""


import heapq


def last_stone_weight(stones: list[int]) -> int:
    heap = [-s for s in stones]          # heapq is a min-heap: store negatives to get the largest first
    heapq.heapify(heap)
    while len(heap) > 1:
        y = -heapq.heappop(heap)         # heaviest
        x = -heapq.heappop(heap)         # second heaviest
        if y != x:
            heapq.heappush(heap, -(y - x))   # the smashed stone goes back with the difference
    return -heap[0] if heap else 0


class Solution:
    def lastStoneWeight(self, stones):
        return last_stone_weight(stones=stones)
