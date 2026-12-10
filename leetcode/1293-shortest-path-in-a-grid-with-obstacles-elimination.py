"""LeetCode 1293. Shortest Path in a Grid with Obstacles Elimination (Hard)
https://leetcode.com/problems/shortest-path-in-a-grid-with-obstacles-elimination/

Explained in lesson 36.5: https://s-masif.github.io/dsa/interview/more-mocks/
Generated from the handbook's tested code by tools/make_judge_ready.py. Paste the whole file into LeetCode.
"""


from collections import deque


def shortest_path_with_eliminations(grid: list[list[int]], k: int) -> int:
    rows, cols = len(grid), len(grid[0])
    if k >= rows + cols - 3:
        return rows + cols - 2               # enough removals to walk the plain staircase path
    start = (0, 0, k)                        # state: cell plus removals still available
    seen, queue, steps = {start}, deque([start]), 0
    while queue:
        for _ in range(len(queue)):          # one BFS level = one more step
            r, c, left = queue.popleft()
            if (r, c) == (rows - 1, cols - 1):
                return steps
            for nr, nc in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):
                if 0 <= nr < rows and 0 <= nc < cols:
                    state = (nr, nc, left - grid[nr][nc])     # stepping onto a 1 uses a removal
                    if state[2] >= 0 and state not in seen:
                        seen.add(state)
                        queue.append(state)
        steps += 1
    return -1


class Solution:
    def shortestPath(self, grid, k):
        return shortest_path_with_eliminations(grid=grid, k=k)
