"""LeetCode 1971. Find if Path Exists in Graph (Easy)
https://leetcode.com/problems/find-if-path-exists-in-graph/

Explained in lesson 21.2: https://s-masif.github.io/dsa/graphs/bfs-dfs/
Generated from the handbook's tested code by tools/make_judge_ready.py. Paste the whole file into LeetCode.
"""


from collections import deque


def adjacency_list(n: int, edges: list[tuple[int, int]], directed: bool = False) -> list[list[int]]:
    """Nodes are 0..n-1. graph[u] lists the neighbours of u."""
    graph = [[] for _ in range(n)]
    for u, v in edges:
        graph[u].append(v)
        if not directed:
            graph[v].append(u)  # an undirected edge goes both ways
    return graph


def bfs_distances(graph: list[list[int]], source: int) -> list[int]:
    """Fewest edges from source to every node (-1 if unreachable)."""
    dist = [-1] * len(graph)
    dist[source] = 0
    queue = deque([source])
    while queue:
        u = queue.popleft()
        for v in graph[u]:
            if dist[v] == -1:  # first time seen = shortest distance
                dist[v] = dist[u] + 1
                queue.append(v)
    return dist


def valid_path(n: int, edges: list[list[int]], source: int, destination: int) -> bool:
    return bfs_distances(adjacency_list(n, [tuple(e) for e in edges]), source)[destination] != -1


class Solution:
    def validPath(self, n, edges, source, destination):
        return valid_path(n=n, edges=edges, source=source, destination=destination)
