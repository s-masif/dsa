"""LeetCode 1334. Find the City With the Smallest Number of Neighbors at a Threshold Distance (Medium)
https://leetcode.com/problems/find-the-city-with-the-smallest-number-of-neighbors-at-a-threshold-distance/

Explained in lesson 24.3: https://s-masif.github.io/dsa/graphs/bellman-ford-floyd/
Generated from the handbook's tested code by tools/make_judge_ready.py. Paste the whole file into LeetCode.
"""


def floyd_warshall(n: int, edges: list[tuple[int, int, int]]) -> list[list[float]]:
    dist = [[0 if i == j else float("inf") for j in range(n)] for i in range(n)]
    for u, v, w in edges:
        dist[u][v] = min(dist[u][v], w)
    for k in range(n):  # allow k as an intermediate stop
        for i in range(n):
            for j in range(n):
                if dist[i][k] + dist[k][j] < dist[i][j]:
                    dist[i][j] = dist[i][k] + dist[k][j]
    return dist


def find_the_city(n: int, edges: list[list[int]], distanceThreshold: int) -> int:  # noqa: N803
    both_ways = [(u, v, w) for u, v, w in edges] + [(v, u, w) for u, v, w in edges]   # roads are two-way
    dist = floyd_warshall(n, both_ways)
    best_city, fewest = -1, n + 1
    for city in range(n):
        reachable = sum(1 for other in range(n) if other != city and dist[city][other] <= distanceThreshold)
        if reachable <= fewest:          # "<=" keeps the larger city number when counts tie
            best_city, fewest = city, reachable
    return best_city


class Solution:
    def findTheCity(self, n, edges, distanceThreshold):
        return find_the_city(n=n, edges=edges, distanceThreshold=distanceThreshold)
