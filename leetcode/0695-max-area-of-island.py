"""LeetCode 695. Max Area of Island (Medium)
https://leetcode.com/problems/max-area-of-island/

Explained in lesson 21.2: https://s-masif.github.io/dsa/graphs/bfs-dfs/
Generated from the handbook's tested code by tools/make_judge_ready.py. Paste the whole file into LeetCode.
"""


STEPS = ((1, 0), (-1, 0), (0, 1), (0, -1))


def max_area_of_island(grid: list[list[int]]) -> int:
    rows, cols = len(grid), len(grid[0])
    seen, best = set(), 0
    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == 1 and (r, c) not in seen:
                seen.add((r, c))
                stack, area = [(r, c)], 0
                while stack:                         # one search = one island; count its cells
                    i, j = stack.pop()
                    area += 1
                    for di, dj in STEPS:
                        ni, nj = i + di, j + dj
                        if 0 <= ni < rows and 0 <= nj < cols and grid[ni][nj] == 1 and (ni, nj) not in seen:
                            seen.add((ni, nj))
                            stack.append((ni, nj))
                best = max(best, area)
    return best


class Solution:
    def maxAreaOfIsland(self, grid):
        return max_area_of_island(grid=grid)
