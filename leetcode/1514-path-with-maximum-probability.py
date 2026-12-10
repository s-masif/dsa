"""LeetCode 1514. Path with Maximum Probability (Medium)
https://leetcode.com/problems/path-with-maximum-probability/

Explained in lesson 24.1: https://s-masif.github.io/dsa/graphs/dijkstra/
Generated from the handbook's tested code by tools/make_judge_ready.py. Paste the whole file into LeetCode.
"""


import heapq


def max_probability(n: int, edges: list[list[int]], succProb: list[float],  # noqa: N803
                    start: int, end: int) -> float:
    graph = [[] for _ in range(n)]
    for (a, b), p in zip(edges, succProb):
        graph[a].append((b, p))
        graph[b].append((a, p))
    best = [0.0] * n
    best[start] = 1.0
    heap = [(-1.0, start)]                       # negate: heapq pops the smallest, we want the largest
    while heap:
        neg, u = heapq.heappop(heap)
        p = -neg
        if u == end:
            return p
        if p < best[u]:
            continue
        for v, q in graph[u]:
            if p * q > best[v]:                       # multiplying by q <= 1 never makes a route more likely
                best[v] = p * q
                heapq.heappush(heap, (-best[v], v))
    return 0.0


class Solution:
    def maxProbability(self, n, edges, succProb, start_node, end_node):
        return max_probability(n, edges, succProb, start_node, end_node)
