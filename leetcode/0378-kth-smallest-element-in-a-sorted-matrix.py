"""LeetCode 378. Kth Smallest Element in a Sorted Matrix (Medium)
https://leetcode.com/problems/kth-smallest-element-in-a-sorted-matrix/

Explained in lesson 19.2: https://s-masif.github.io/dsa/trees/heap-patterns/
Generated from the handbook's tested code by tools/make_judge_ready.py. Paste the whole file into LeetCode.
"""


import heapq


def kth_smallest_matrix(matrix: list[list[int]], k: int) -> int:
    n = len(matrix)
    heap = [(matrix[r][0], r, 0) for r in range(min(n, k))]   # the front of each row (rows past k can't matter)
    heapq.heapify(heap)
    for _ in range(k - 1):                       # remove the k - 1 smallest values
        _, r, c = heapq.heappop(heap)
        if c + 1 < n:
            heapq.heappush(heap, (matrix[r][c + 1], r, c + 1))
    return heap[0][0]                            # the k-th smallest is now at the top


class Solution:
    def kthSmallest(self, matrix, k):
        return kth_smallest_matrix(matrix=matrix, k=k)
