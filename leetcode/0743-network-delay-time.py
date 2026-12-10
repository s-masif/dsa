"""LeetCode 743. Network Delay Time (Medium)
https://leetcode.com/problems/network-delay-time/

Explained in lesson 24.1: https://s-masif.github.io/dsa/graphs/dijkstra/
Generated from the handbook's tested code by tools/make_judge_ready.py. Paste the whole file into LeetCode.
"""


from collections import defaultdict
import heapq


def dijkstra(n: int, edges: list[tuple[int, int, int]], source: int) -> list[float]:
    """Shortest distances from source with non-negative edge weights. Edges are directed (u, v, w)."""
    graph = defaultdict(list)
    for u, v, w in edges:
        graph[u].append((v, w))
    dist = [float("inf")] * n
    dist[source] = 0
    heap = [(0, source)]
    while heap:
        d, u = heapq.heappop(heap)
        if d > dist[u]:
            continue  # an outdated entry: u was already settled with a shorter distance
        for v, w in graph[u]:
            if d + w < dist[v]:  # relax the edge u -> v
                dist[v] = d + w
                heapq.heappush(heap, (dist[v], v))
    return dist


def network_delay_time(times: list[list[int]], n: int, k: int) -> int:
    dist = dijkstra(n + 1, [tuple(t) for t in times], k)[1:]   # nodes are numbered 1..n
    slowest = max(dist)
    return -1 if slowest == float("inf") else slowest            # some node is never reached


class Solution:
    def networkDelayTime(self, times, n, k):
        return network_delay_time(times=times, n=n, k=k)
