"""LeetCode 2846. Minimum Edge Weight Equilibrium Queries in a Tree (Hard)
https://leetcode.com/problems/minimum-edge-weight-equilibrium-queries-in-a-tree/

Explained in lesson 33.2: https://s-masif.github.io/dsa/extended/binary-lifting/
Generated from the handbook's tested code by tools/make_judge_ready.py. Paste the whole file into LeetCode.
"""


from collections import deque


def min_operations_queries(n: int, edges: list[list[int]], queries: list[list[int]]) -> list[int]:
    graph = [[] for _ in range(n)]
    for u, v, w in edges:
        graph[u].append((v, w))
        graph[v].append((u, w))
    # BFS from node 0: parent, depth, and count[v][w] = edges of weight w on the path root -> v
    parent, depth = [-1] * n, [0] * n
    count = [[0] * 27 for _ in range(n)]
    seen, queue = [False] * n, deque([0])
    seen[0] = True
    while queue:
        u = queue.popleft()
        for v, w in graph[u]:
            if not seen[v]:
                seen[v] = True
                parent[v], depth[v] = u, depth[u] + 1
                count[v] = count[u][:]
                count[v][w] += 1
                queue.append(v)
    # binary lifting table, as in Kth Ancestor
    levels = max(1, n.bit_length())
    up = [[p if p != -1 else 0 for p in parent]]       # the root's "parent" is itself
    for _ in range(1, levels):
        prev = up[-1]
        up.append([prev[prev[v]] for v in range(n)])

    def lca(a: int, b: int) -> int:
        if depth[a] < depth[b]:
            a, b = b, a
        diff = depth[a] - depth[b]
        for j in range(levels):                        # 1. lift the deeper node to the same depth
            if diff >> j & 1:
                a = up[j][a]
        if a == b:
            return a
        for j in reversed(range(levels)):              # 2. lift both while they stay different
            if up[j][a] != up[j][b]:
                a, b = up[j][a], up[j][b]
        return up[0][a]                                # now they are children of the answer

    answer = []
    for a, b in queries:
        c = lca(a, b)
        path_len = depth[a] + depth[b] - 2 * depth[c]
        keep = max(count[a][w] + count[b][w] - 2 * count[c][w] for w in range(1, 27))
        answer.append(path_len - keep)                 # change every edge except the most common weight
    return answer


class Solution:
    def minOperationsQueries(self, n, edges, queries):
        return min_operations_queries(n=n, edges=edges, queries=queries)
