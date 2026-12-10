"""LeetCode 802. Find Eventual Safe States (Medium)
https://leetcode.com/problems/find-eventual-safe-states/

Explained in lesson 22.1: https://s-masif.github.io/dsa/graphs/topological-sort/
Generated from the handbook's tested code by tools/make_judge_ready.py. Paste the whole file into LeetCode.
"""


from collections import deque


def eventual_safe_nodes(graph: list[list[int]]) -> list[int]:
    n = len(graph)
    incoming = [[] for _ in range(n)]       # the graph with every edge reversed
    unresolved = [len(out) for out in graph]  # outgoing edges not yet known to lead somewhere safe
    for u, out in enumerate(graph):
        for v in out:
            incoming[v].append(u)
    safe = deque(u for u in range(n) if unresolved[u] == 0)   # terminal nodes are safe
    is_safe = [False] * n
    while safe:                              # Kahn's algorithm, run backwards from the terminal nodes
        v = safe.popleft()
        is_safe[v] = True
        for u in incoming[v]:
            unresolved[u] -= 1
            if unresolved[u] == 0:           # every edge out of u leads to a safe node
                safe.append(u)
    return [u for u in range(n) if is_safe[u]]


class Solution:
    def eventualSafeNodes(self, graph):
        return eventual_safe_nodes(graph=graph)
