"""LeetCode 1631. Path With Minimum Effort (Medium)
https://leetcode.com/problems/path-with-minimum-effort/

Explained in lesson 24.1: https://s-masif.github.io/dsa/graphs/dijkstra/
Generated from the handbook's tested code by tools/make_judge_ready.py. Paste the whole file into LeetCode.
"""


import heapq


def minimum_effort_path(heights: list[list[int]]) -> int:
    rows, cols = len(heights), len(heights[0])
    effort = [[float("inf")] * cols for _ in range(rows)]
    effort[0][0] = 0
    heap = [(0, 0, 0)]                                # (effort of the best route so far, row, column)
    while heap:
        e, r, c = heapq.heappop(heap)
        if (r, c) == (rows - 1, cols - 1):
            return e                                  # popped = settled: this is the least possible effort
        if e > effort[r][c]:
            continue                                  # an outdated entry
        for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            nr, nc = r + dr, c + dc
            if 0 <= nr < rows and 0 <= nc < cols:
                step = max(e, abs(heights[nr][nc] - heights[r][c]))   # a route's cost is its biggest climb
                if step < effort[nr][nc]:
                    effort[nr][nc] = step
                    heapq.heappush(heap, (step, nr, nc))
    return 0


class Solution:
    def minimumEffortPath(self, heights):
        return minimum_effort_path(heights=heights)
