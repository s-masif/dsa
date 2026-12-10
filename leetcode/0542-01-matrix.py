"""LeetCode 542. 01 Matrix (Medium)
https://leetcode.com/problems/01-matrix/

Explained in lesson 21.2: https://s-masif.github.io/dsa/graphs/bfs-dfs/
Generated from the handbook's tested code by tools/make_judge_ready.py. Paste the whole file into LeetCode.
"""


from collections import deque


STEPS = ((1, 0), (-1, 0), (0, 1), (0, -1))


def update_matrix(mat: list[list[int]]) -> list[list[int]]:
    rows, cols = len(mat), len(mat[0])
    dist = [[-1] * cols for _ in range(rows)]
    queue = deque()
    for r in range(rows):
        for c in range(cols):
            if mat[r][c] == 0:
                dist[r][c] = 0
                queue.append((r, c))                 # every 0 is a source at distance 0
    while queue:
        r, c = queue.popleft()
        for dr, dc in STEPS:
            nr, nc = r + dr, c + dc
            if 0 <= nr < rows and 0 <= nc < cols and dist[nr][nc] == -1:
                dist[nr][nc] = dist[r][c] + 1         # first reached = nearest 0
                queue.append((nr, nc))
    return dist


class Solution:
    def updateMatrix(self, mat):
        return update_matrix(mat=mat)
