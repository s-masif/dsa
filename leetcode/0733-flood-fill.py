"""LeetCode 733. Flood Fill (Easy)
https://leetcode.com/problems/flood-fill/

Explained in lesson 21.2: https://s-masif.github.io/dsa/graphs/bfs-dfs/
Generated from the handbook's tested code by tools/make_judge_ready.py. Paste the whole file into LeetCode.
"""


STEPS = ((1, 0), (-1, 0), (0, 1), (0, -1))


def flood_fill(image: list[list[int]], sr: int, sc: int, color: int) -> list[list[int]]:
    old = image[sr][sc]
    if old == color:
        return image                    # nothing to do, and without this check the search would never stop
    rows, cols = len(image), len(image[0])
    image[sr][sc] = color               # recolouring a cell also marks it as visited
    stack = [(sr, sc)]
    while stack:
        r, c = stack.pop()
        for dr, dc in STEPS:
            nr, nc = r + dr, c + dc
            if 0 <= nr < rows and 0 <= nc < cols and image[nr][nc] == old:
                image[nr][nc] = color
                stack.append((nr, nc))
    return image


class Solution:
    def floodFill(self, image, sr, sc, color):
        return flood_fill(image=image, sr=sr, sc=sc, color=color)
