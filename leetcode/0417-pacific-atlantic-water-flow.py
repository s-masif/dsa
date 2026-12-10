"""LeetCode 417. Pacific Atlantic Water Flow (Medium)
https://leetcode.com/problems/pacific-atlantic-water-flow/

Explained in lesson 21.2: https://s-masif.github.io/dsa/graphs/bfs-dfs/
Generated from the handbook's tested code by tools/make_judge_ready.py. Paste the whole file into LeetCode.
"""


STEPS = ((1, 0), (-1, 0), (0, 1), (0, -1))


def pacific_atlantic(heights: list[list[int]]) -> list[list[int]]:
    rows, cols = len(heights), len(heights[0])

    def reach(starts):
        """Cells from which water can flow to one of `starts`: search uphill from them."""
        seen = set(starts)
        stack = list(starts)
        while stack:
            r, c = stack.pop()
            for dr, dc in STEPS:
                nr, nc = r + dr, c + dc
                if 0 <= nr < rows and 0 <= nc < cols and (nr, nc) not in seen \
                        and heights[nr][nc] >= heights[r][c]:     # water flows from (nr, nc) down to (r, c)
                    seen.add((nr, nc))
                    stack.append((nr, nc))
        return seen

    pacific = reach([(r, 0) for r in range(rows)] + [(0, c) for c in range(cols)])
    atlantic = reach([(r, cols - 1) for r in range(rows)] + [(rows - 1, c) for c in range(cols)])
    return [[r, c] for r in range(rows) for c in range(cols) if (r, c) in pacific and (r, c) in atlantic]


class Solution:
    def pacificAtlantic(self, heights):
        return pacific_atlantic(heights=heights)
