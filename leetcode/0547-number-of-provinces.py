"""LeetCode 547. Number of Provinces (Medium)
https://leetcode.com/problems/number-of-provinces/

Explained in lesson 21.2: https://s-masif.github.io/dsa/graphs/bfs-dfs/
Generated from the handbook's tested code by tools/make_judge_ready.py. Paste the whole file into LeetCode.
"""


def find_circle_num(isConnected: list[list[int]]) -> int:  # noqa: N803
    n = len(isConnected)
    seen, provinces = [False] * n, 0
    for start in range(n):
        if seen[start]:
            continue
        provinces += 1                               # nobody reached this city yet: a new province
        seen[start] = True
        stack = [start]
        while stack:
            u = stack.pop()
            for v in range(n):                       # the matrix row lists u's neighbours
                if isConnected[u][v] and not seen[v]:
                    seen[v] = True
                    stack.append(v)
    return provinces


class Solution:
    def findCircleNum(self, isConnected):
        return find_circle_num(isConnected=isConnected)
