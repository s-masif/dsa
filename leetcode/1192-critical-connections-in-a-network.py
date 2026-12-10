"""LeetCode 1192. Critical Connections in a Network (Hard)
https://leetcode.com/problems/critical-connections-in-a-network/

Explained in lesson 33.1: https://s-masif.github.io/dsa/extended/advanced-graphs/
Generated from the handbook's tested code by tools/make_judge_ready.py. Paste the whole file into LeetCode.
"""


from collections import defaultdict


def bridges(n: int, edges: list[tuple[int, int]]) -> list[tuple[int, int]]:
    """Edges whose removal disconnects the graph (Tarjan's low-link). Recursive: fine for small graphs."""
    graph = defaultdict(list)
    for idx, (u, v) in enumerate(edges):
        graph[u].append((v, idx))
        graph[v].append((u, idx))
    disc, low = [-1] * n, [0] * n  # discovery time; lowest time reachable from the subtree
    result, timer = [], [0]

    def dfs(u: int, parent_edge: int) -> None:
        disc[u] = low[u] = timer[0]
        timer[0] += 1
        for v, idx in graph[u]:
            if idx == parent_edge:
                continue  # do not go straight back along the same edge
            if disc[v] == -1:
                dfs(v, idx)
                low[u] = min(low[u], low[v])
                if low[v] > disc[u]:  # v's subtree cannot reach u or above without this edge
                    result.append(tuple(sorted(edges[idx])))
            else:
                low[u] = min(low[u], disc[v])

    for s in range(n):
        if disc[s] == -1:
            dfs(s, -1)
    return sorted(result)


def critical_connections(n: int, connections: list[list[int]]) -> list[list[int]]:
    return [list(e) for e in bridges(n, [tuple(c) for c in connections])]


class Solution:
    def criticalConnections(self, n, connections):
        return critical_connections(n=n, connections=connections)
