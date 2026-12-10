"""LeetCode 847. Shortest Path Visiting All Nodes (Hard)
https://leetcode.com/problems/shortest-path-visiting-all-nodes/

Explained in lesson 29.1: https://s-masif.github.io/dsa/dp/advanced-dp/
Generated from the handbook's tested code by tools/make_judge_ready.py. Paste the whole file into LeetCode.
"""


from collections import deque


def shortest_path_length(graph: list[list[int]]) -> int:
    n = len(graph)
    full = (1 << n) - 1
    # state = (node we stand on, set of nodes visited so far); BFS because every edge costs 1
    start = [(v, 1 << v) for v in range(n)]   # we may start anywhere
    dist = {state: 0 for state in start}
    queue = deque(start)
    while queue:
        v, seen = queue.popleft()
        if seen == full:
            return dist[(v, seen)]
        for u in graph[v]:
            nxt = (u, seen | 1 << u)
            if nxt not in dist:
                dist[nxt] = dist[(v, seen)] + 1
                queue.append(nxt)
    return 0


class Solution:
    def shortestPathLength(self, graph):
        return shortest_path_length(graph=graph)
