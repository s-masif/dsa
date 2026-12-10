"""LeetCode 787. Cheapest Flights Within K Stops (Medium)
https://leetcode.com/problems/cheapest-flights-within-k-stops/

Explained in lesson 24.3: https://s-masif.github.io/dsa/graphs/bellman-ford-floyd/
Generated from the handbook's tested code by tools/make_judge_ready.py. Paste the whole file into LeetCode.
"""


def bellman_ford(n: int, edges: list[tuple[int, int, int]], source: int, max_edges: int | None = None):
    """Shortest distances allowing negative weights, using paths of at most max_edges edges (default n - 1).

    Returns (dist, has_negative_cycle). The cycle check is only meaningful when max_edges is None.
    """
    rounds = n - 1 if max_edges is None else max_edges
    dist = [float("inf")] * n
    dist[source] = 0
    for _ in range(rounds):
        prev = dist[:]  # relax from last round's values: at most one more edge per round
        for u, v, w in edges:
            if prev[u] + w < dist[v]:
                dist[v] = prev[u] + w
    negative_cycle = max_edges is None and any(dist[u] + w < dist[v] for u, v, w in edges)
    return dist, negative_cycle


def find_cheapest_price(n: int, flights: list[list[int]], src: int, dst: int, k: int) -> int:
    # at most k stops = at most k + 1 flights, so run k + 1 rounds of Bellman-Ford
    dist, _ = bellman_ford(n, [tuple(f) for f in flights], src, max_edges=k + 1)
    return -1 if dist[dst] == float("inf") else dist[dst]


class Solution:
    def findCheapestPrice(self, n, flights, src, dst, k):
        return find_cheapest_price(n=n, flights=flights, src=src, dst=dst, k=k)
